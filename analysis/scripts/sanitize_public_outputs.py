#!/usr/bin/env python3
"""Create public-safe aggregate tables from the detailed outputs of analyze.py.

This script expects private detailed aggregate tables in analysis/aggregated-data/
and writes only disclosure-controlled tables to analysis/public-data/.
Never commit analysis/aggregated-data/ or data/private/.
"""
from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd

MIN_CELL = 5
ROOT = Path(__file__).resolve().parents[2]
SRC_DEFAULT = ROOT / "analysis" / "aggregated-data"
OUT_DEFAULT = ROOT / "analysis" / "public-data"

def load(src: Path, name: str) -> pd.DataFrame:
    p = src / f"{name}.csv"
    if not p.exists():
        raise FileNotFoundError(f"Required analysis table not found: {p.name}")
    return pd.read_csv(p)

def check_safe(df: pd.DataFrame, label: str) -> None:
    if "n" in df.columns and (df["n"].fillna(0).astype(int).between(1, MIN_CELL-1)).any():
        raise ValueError(f"{label}: a public cell below {MIN_CELL} remains.")

def save(df: pd.DataFrame, out: Path, name: str) -> None:
    check_safe(df, name)
    df.to_csv(out / f"{name}.csv", index=False)

def main() -> None:
    ap=argparse.ArgumentParser()
    ap.add_argument('--source',type=Path,default=SRC_DEFAULT)
    ap.add_argument('--output',type=Path,default=OUT_DEFAULT)
    args=ap.parse_args(); src=args.source; out=args.output; out.mkdir(parents=True,exist_ok=True)

    # Safe descriptive completeness counts (no individual-level rows).
    save(load(src,'participation_completeness'),out,'participant_completeness')

    # Demographic tables: the upstream analysis must already have merged cells.
    for name in ('age_groups','occupation_categories'):
        df=load(src,name)
        check_safe(df,name)
        save(df,out,name)

    # Age summary is reduced to non-sensitive public metrics only.
    age=load(src,'age_summary')
    keep=age[age.metric.isin(['n_reported','n_not_reported','median_age'])].copy()
    if 'metric' in keep.columns and 'value' in keep.columns:
        keep.loc[keep.metric=='median_age','value']=pd.to_numeric(keep.loc[keep.metric=='median_age','value']).round(0)
    keep.to_csv(out/'age_summary_public.csv',index=False)

    # Multi-select tables: omit any category below the minimum threshold.
    for name in ('communication_channels','suspicious_indicators'):
        df=load(src,name)
        df=df[pd.to_numeric(df.n,errors='coerce').fillna(0).astype(int).ge(MIN_CELL)].copy()
        save(df,out,name)

    # Phishing categories and indicator-breadth groups are exhaustive;
    # all cells must meet the threshold or publication stops.
    for name in ('phishing_awareness','indicator_breadth'):
        df=load(src,name); check_safe(df,name); save(df,out,name)

    # No exact split of daily-use frequency: combine all available options.
    freq=load(src,'internet_frequency')
    den=int(pd.to_numeric(freq.denominator_n).max())
    total=int(pd.to_numeric(freq.n).sum())
    if total != den:
        raise ValueError('Internet frequency options do not sum to the valid-response denominator.')
    pd.DataFrame([{'category':'At least daily internet use (combined response options)',
                   'n':total,'denominator_n':den,'pct':round(100*total/den,1)}]).to_csv(out/'internet_use_summary.csv',index=False)

    # Scenario-level rows reveal small complementary groups. Publish only the
    # aggregate across all four scenarios plus the already-merged person-level
    # distribution (after checking its cell sizes).
    sc=load(src,'scenario_results')
    secure=int(pd.to_numeric(sc.n_secure).sum())
    opportunities=int(pd.to_numeric(sc.valid_n).sum())
    other=opportunities-secure
    if min(secure,other) < MIN_CELL:
        raise ValueError('Aggregate scenario totals do not meet the disclosure threshold.')
    pd.DataFrame([{'metric':'Security-conscious selections across all four scenarios',
                   'n_secure':secure,'n_other':other,'response_opportunities':opportunities,
                   'pct_secure':round(100*secure/opportunities,1),
                   'pct_other':round(100*other/opportunities,1)}]).to_csv(out/'scenario_aggregate.csv',index=False)
    dist=load(src,'scenario_secure_count'); check_safe(dist,'scenario_secure_count')
    save(dist,out,'scenario_participant_distribution')

    # Do not export star-rating frequencies or the positive-rating count. With
    # N=82, the complementary low-rating cell could be reconstructed.
    rating=load(src,'rating_summary')
    mean=float(rating.loc[rating.metric=='mean_rating','value'].iloc[0])
    median=float(rating.loc[rating.metric=='median_rating','value'].iloc[0])
    pd.DataFrame([{'metric':'Mean rating (rounded to one decimal)','value':f'{mean:.1f} / 5'},
                  {'metric':'Median rating','value':f'{median:g}'}]).to_csv(out/'rating_summary_public.csv',index=False)

    # The contradictory indicator response is described qualitatively only.
    # Never export its exact count or an exclusion-adjusted count.
    summary=load(src,'indicator_summary')
    row=summary[summary.metric=='selected_all_five_warning_signs']
    if not row.empty:
        row.to_csv(out/'indicator_summary_public.csv',index=False)

    # Strip private source fingerprint and any unexpected identifying metadata.
    meta_path=src/'analysis_metadata.json'
    source_meta=json.loads(meta_path.read_text()) if meta_path.exists() else {}
    public_meta={k:source_meta[k] for k in ('N_analysed','n_excluded_by_row','n_excluded_no_consent','min_cell_size') if k in source_meta}
    public_meta.update({'minimum_public_cell_size':MIN_CELL,
                        'private_source_hash_published':False,
                        'individual_records_published':False,
                        'scenario_level_counts_published':False,
                        'rating_distribution_published':False})
    (out/'public_metadata.json').write_text(json.dumps(public_meta,indent=2)+'\n')
    print(f'Wrote disclosure-controlled public tables to {out}')

if __name__=='__main__': main()

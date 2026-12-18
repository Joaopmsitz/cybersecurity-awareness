#!/usr/bin/env python3
"""Generate the seven public figures from disclosure-controlled CSVs only."""
from pathlib import Path
import textwrap
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import PercentFormatter

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"analysis"/"public-data"
OUT=ROOT/"results"/"figures"
BLUE="#1F4E79"; MID="#5B8DB8"; ORANGE="#D9822B"; GREY="#8A94A6"; LIGHT="#DDE3EA"; TEXT="#1F2933"; MUTED="#5F6B7A"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9.5,"figure.facecolor":"white"})

def read(name): return pd.read_csv(DATA/name)
def base(title,subtitle,foot):
    f=plt.figure(figsize=(10,5.8),dpi=150)
    f.text(.045,.965,title,ha="left",va="top",fontsize=16,fontweight="bold",color=TEXT)
    f.text(.045,.91,subtitle,ha="left",va="top",fontsize=9,color=MUTED)
    f.text(.045,.025,foot+"  N = 82. Voluntary convenience sample; descriptive only, not generalisable.",ha="left",va="bottom",fontsize=7.2,color=MUTED,wrap=True)
    return f

def hbar(ax,labels,pcts,ns,colors=None,wrap=32):
    y=np.arange(len(labels)); colors=colors or [BLUE]*len(labels)
    ax.barh(y,pcts,color=colors,height=.62,zorder=3); ax.set_yticks(y); ax.set_yticklabels([textwrap.fill(str(v),wrap) for v in labels]); ax.invert_yaxis(); ax.set_xlim(0,100); ax.set_xticks(np.arange(0,101,20)); ax.xaxis.set_major_formatter(PercentFormatter(100)); ax.tick_params(left=False); ax.grid(axis="x",color=LIGHT); ax.set_axisbelow(True)
    for s in ["top","right","left"]: ax.spines[s].set_visible(False)
    for i,(p,n) in enumerate(zip(pcts,ns)):
        label=f"{int(n)} ({p:.1f}%)"
        ax.text(p-1.2 if p>=65 else p+1.1,i,label,ha="right" if p>=65 else "left",va="center",color="white" if p>=65 else TEXT,fontsize=8.5,fontweight="bold" if p>=65 else "normal")

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    occ=read("occupation_categories.csv"); comp=read("participant_completeness.csv")
    f=base("Participant profile","Occupation groups among respondents who provided an occupation; completeness of optional profile questions.","Broad author-coded occupations; small groups were merged.")
    gs=f.add_gridspec(1,2,left=.26,right=.96,top=.78,bottom=.20,wspace=.72,width_ratios=[1.55,1]); a=f.add_subplot(gs[0]); hbar(a,occ.category,occ.pct,occ.n,[GREY if str(x).startswith("Other") else BLUE for x in occ.category],29); a.set_title("Occupation group (n = 73)",loc="left")
    b=f.add_subplot(gs[1]); sub=comp.iloc[:3]; hbar(b,sub.question,sub.pct_valid,sub.valid_n,[MID]*3,20); b.set_title("Optional profile questions answered",loc="left"); f.savefig(OUT/"fig01_participant_profile.png",dpi=300,bbox_inches="tight"); plt.close(f)

    age=read("age_groups.csv"); f=base("Age group distribution","Share of the 70 respondents who reported age; 12 did not answer. Median age: 22 years.","Adjacent bands were merged to keep every public category at five or more; no age-based cross-tabulations.")
    a=f.add_axes([.14,.20,.80,.58]); hbar(a,age.category,age.pct,age.n,wrap=16); a.set_xlabel("% of respondents reporting age"); f.savefig(OUT/"fig02_age_groups.png",dpi=300,bbox_inches="tight"); plt.close(f)

    ch=read("communication_channels.csv").sort_values("pct"); f=base("Channels through which participants receive messages with links","Multiple selections were allowed; percentages may exceed 100% when added.","One low-frequency option was omitted under the minimum public cell-size rule.")
    a=f.add_axes([.30,.19,.66,.62]); hbar(a,ch.category,ch.pct,ch.n,wrap=33); a.set_xlabel("% of all respondents"); f.savefig(OUT/"fig03_communication_channels.png",dpi=300,bbox_inches="tight"); plt.close(f)

    ph=read("phishing_awareness.csv"); f=base("Prior awareness of phishing (self-reported)","Share of the 82 respondents selecting each statement; this is familiarity with the term, not demonstrated recognition.","Self-reported awareness is not a direct measure of practical skill.")
    a=f.add_axes([.30,.21,.66,.59]); hbar(a,ph.category,ph.pct,ph.n,[BLUE,MID,GREY],34); a.set_xlabel("% of respondents"); f.savefig(OUT/"fig04_phishing_awareness.png",dpi=300,bbox_inches="tight"); plt.close(f)

    ind=read("suspicious_indicators.csv").sort_values("pct"); br=read("indicator_breadth.csv"); f=base("Recognition of suspicious-message indicators","Left: selected warning signs. Right: number of five genuine signs selected per participant.","A low-frequency option was omitted. A contradictory selection pattern was retained; its frequency is withheld.")
    gs=f.add_gridspec(1,2,left=.30,right=.96,top=.78,bottom=.21,wspace=.7,width_ratios=[1.55,1]); a=f.add_subplot(gs[0]); hbar(a,ind.category,ind.pct,ind.n,wrap=33); a.set_title("Each warning sign selected",loc="left"); b=f.add_subplot(gs[1]); hbar(b,br.category,br.pct,br.n,[MID]*len(br),22); b.set_title("Signs selected per participant",loc="left"); f.savefig(OUT/"fig05_suspicious_indicators.png",dpi=300,bbox_inches="tight"); plt.close(f)

    sc=read("scenario_aggregate.csv").iloc[0]; dist=read("scenario_participant_distribution.csv"); f=base("Practical scenarios: aggregate response pattern","Across all four hypothetical scenarios, most response opportunities received the project-defined security-conscious answer.","Per-scenario counts are suppressed. Aggregate denominator: 328 response opportunities (82 people × 4 scenarios), not 328 people.")
    gs=f.add_gridspec(1,2,left=.14,right=.96,top=.76,bottom=.22,wspace=.45,width_ratios=[1.3,1]); a=f.add_subplot(gs[0]); a.barh([0],[sc.pct_secure],color=BLUE,height=.45); a.barh([0],[sc.pct_other],left=[sc.pct_secure],color=ORANGE,height=.45); a.set_xlim(0,100); a.xaxis.set_major_formatter(PercentFormatter(100)); a.set_yticks([0]); a.set_yticklabels(["All four scenarios"]); a.set_xlabel("% of 328 response opportunities"); a.text(sc.pct_secure/2,0,f"{int(sc.n_secure)} / {int(sc.response_opportunities)}\n{sc.pct_secure:.1f}%",ha="center",va="center",color="white",fontweight="bold"); a.text(sc.pct_secure+sc.pct_other/2,0,str(int(sc.n_other)),ha="center",va="center",color="white",fontweight="bold"); a.grid(axis="x",color=LIGHT); a.set_axisbelow(True); a.set_title("Aggregate answer selections",loc="left"); [a.spines[s].set_visible(False) for s in ["top","right","left"]]
    b=f.add_subplot(gs[1]); hbar(b,dist.category,dist.pct,dist.n,[BLUE,MID],25); b.set_title("Participant-level result",loc="left"); b.set_xlabel("% of participants"); f.savefig(OUT/"fig06_practical_scenarios.png",dpi=300,bbox_inches="tight"); plt.close(f)

    r=read("rating_summary_public.csv").set_index("metric").value; mean=float(str(r.loc["Mean rating (rounded to one decimal)"]).split()[0]); med=str(r.loc["Median rating"]); f=base("Evaluation of the educational guidance","One five-star item asked whether the guidance was clear and useful. Detailed frequencies are withheld under the disclosure rule.","Mean and median are satisfaction descriptors, not evidence of knowledge gain; the question combines two dimensions.")
    f.text(.28,.56,"MEAN RATING",ha="center",fontsize=11,color=MUTED,fontweight="bold")
    f.text(.28,.39,f"{mean:.1f} / 5",ha="center",fontsize=34,color=BLUE,fontweight="bold")
    f.text(.72,.56,"MEDIAN RATING",ha="center",fontsize=11,color=MUTED,fontweight="bold")
    f.text(.72,.39,med,ha="center",fontsize=34,color=BLUE,fontweight="bold")
    f.text(.5,.23,"Detailed star-rating counts are not published because small categories could be reconstructed.",ha="center",fontsize=8,color=MUTED)
    f.savefig(OUT/"fig07_guidance_evaluation.png",dpi=300,bbox_inches="tight"); plt.close(f)
    print(f"Generated 7 public-safe figures in {OUT}")

if __name__=="__main__": main()

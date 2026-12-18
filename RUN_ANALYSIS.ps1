$ErrorActionPreference = "Stop"
$repo = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $repo

$workbook = Join-Path $repo "data\private\responses.xlsx"
if (-not (Test-Path $workbook)) { throw "Planilha privada não encontrada." }

Write-Host "[1/4] Análise da planilha..." -ForegroundColor Cyan
python "analysis\scripts\analyze.py" --input $workbook
if ($LASTEXITCODE -ne 0) { throw "Falha na análise da planilha." }

$sanitizer = "analysis\scripts\sanitize_public_outputs.py"
$figures = "analysis\scripts\make_figures.py"

Write-Host "[2/4] Sanitização dos dados públicos..." -ForegroundColor Cyan
if (-not (Test-Path $sanitizer)) { throw "Sanitizador não encontrado." }
python $sanitizer
if ($LASTEXITCODE -ne 0) { throw "Falha na sanitização." }

Write-Host "[3/4] Geração dos gráficos..." -ForegroundColor Cyan
if (-not (Test-Path $figures)) { throw "Gerador de gráficos não encontrado." }
python $figures
if ($LASTEXITCODE -ne 0) { throw "Falha na geração dos gráficos." }

Write-Host "[4/4] Testes..." -ForegroundColor Cyan
python -m unittest discover -s "analysis\scripts" -p "test_*.py" -v
if ($LASTEXITCODE -ne 0) { throw "Os testes falharam." }

Write-Host "`nPIPELINE CONCLUÍDO COM SUCESSO." -ForegroundColor Green
Write-Host "Dados privados permanecem fora da publicação." -ForegroundColor Yellow

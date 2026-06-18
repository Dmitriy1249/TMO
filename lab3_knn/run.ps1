$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

python run_lab.py
if ($LASTEXITCODE -ne 0) {
    Write-Host "Лаба не выполнилась." -ForegroundColor Red
    exit $LASTEXITCODE
}

Write-Host "Лаба выполнена успешно." -ForegroundColor Green

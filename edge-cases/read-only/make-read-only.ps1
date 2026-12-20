# Git doesn't keep the read-only flag. Run this after cloning:
#   powershell -ExecutionPolicy Bypass -File edge-cases/read-only/make-read-only.ps1
Get-ChildItem -Path $PSScriptRoot -Filter 'ro_*.mdz' | ForEach-Object {
    $_.IsReadOnly = $true
    Write-Host "Read-only: $($_.Name)"
}

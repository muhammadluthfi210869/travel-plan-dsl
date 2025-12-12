# Script untuk generate ANTLR parser
# Untuk Windows PowerShell

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Generate ANTLR Parser untuk TravelPlan DSL" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check apakah ANTLR sudah terinstall
Write-Host "Checking ANTLR installation..." -ForegroundColor Yellow

# Generate parser
Write-Host "Generating parser from TravelPlan.g4..." -ForegroundColor Yellow
antlr4 -Dlanguage=Python3 TravelPlan.g4 -o parser -visitor

if ($LASTEXITCODE -eq 0) {
    Write-Host "✅ Parser berhasil di-generate!" -ForegroundColor Green
    Write-Host "📁 Output folder: parser/" -ForegroundColor Green
} else {
    Write-Host "❌ Error saat generate parser!" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Selesai!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

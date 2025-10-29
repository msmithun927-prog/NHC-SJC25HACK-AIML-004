Write-Host "Starting VOXCRYPT..." -ForegroundColor Green
Set-Location "C:\Users\sanju\Downloads\VOXCRYPT\VOXCRYPT"
Write-Host "Starting Streamlit server..." -ForegroundColor Yellow
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Cyan
Write-Host "=" * 50 -ForegroundColor Blue

# Start Streamlit with automatic email bypass
$process = Start-Process -FilePath "python" -ArgumentList "-m", "streamlit", "run", "streamlit_app.py", "--server.port=8501", "--browser.gatherUsageStats=false" -PassThru -NoNewWindow

# Wait for the process
$process.WaitForExit()

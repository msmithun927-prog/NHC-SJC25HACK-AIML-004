@echo off
echo Starting VOXCRYPT...
cd /d "C:\Users\sanju\Downloads\VOXCRYPT\VOXCRYPT"
echo. | python -m streamlit run streamlit_app.py --server.port=8501 --browser.gatherUsageStats=false
pause
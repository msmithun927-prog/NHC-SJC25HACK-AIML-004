@echo off
echo Starting VOXCRYPT Multimodal Fraud Detector...
echo.
echo The application will open in your browser at: http://localhost:8501
echo Press Ctrl+C to stop the application
echo.
python -m streamlit run streamlit_app.py --server.port=8501
pause

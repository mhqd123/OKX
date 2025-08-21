@echo off
echo Starting Python test...
python -c "print('Python is working'); from data_loader import fetch_data; df = fetch_data(); print('Data shape:', df.shape); print(df.tail())"
echo Test completed.
pause


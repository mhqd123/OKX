@echo off
echo Testing data loader...
timeout /t 1 /nobreak >nul
python -u -c "from data_loader import fetch_data; print('Starting test...'); df = fetch_data(symbol='ETH/USDT', timeframe='15m', limit=10); print('Data shape:', df.shape); print('Done.')"
echo Test completed.

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
from data_loader import fetch_data
import json

app = FastAPI(title="Crypto Trading Bot API", version="1.0.0")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Crypto Trading Bot API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "crypto-bot"}

@app.get("/api/data/{symbol}")
async def get_market_data(symbol: str = "ETH/USDT", timeframe: str = "15m", limit: int = 200):
    """
    获取市场数据
    """
    try:
        df = fetch_data(symbol=symbol, timeframe=timeframe, limit=limit)
        
        if df.empty:
            raise HTTPException(status_code=404, detail="No data available")
        
        # 转换为JSON格式
        data = []
        for _, row in df.iterrows():
            data.append({
                "timestamp": row['ts'].isoformat(),
                "open": float(row['open']),
                "high": float(row['high']),
                "low": float(row['low']),
                "close": float(row['close']),
                "volume": float(row['volume'])
            })
        
        return {
            "symbol": symbol,
            "timeframe": timeframe,
            "count": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching data: {str(e)}")

@app.get("/api/symbols")
async def get_available_symbols():
    """
    获取可用的交易对列表
    """
    symbols = [
        "ETH/USDT",
        "BTC/USDT", 
        "ETH/USDT:USDT",
        "BTC/USDT:USDT"
    ]
    return {"symbols": symbols}

@app.get("/api/config")
async def get_config():
    """
    获取当前配置信息
    """
    try:
        with open("config.json", encoding="utf-8") as f:
            config = json.load(f)
        
        # 隐藏敏感信息
        safe_config = config.copy()
        if "apiKey" in safe_config:
            safe_config["apiKey"] = "***"
        if "secret" in safe_config:
            safe_config["secret"] = "***"
        if "password" in safe_config:
            safe_config["password"] = "***"
            
        return safe_config
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading config: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)


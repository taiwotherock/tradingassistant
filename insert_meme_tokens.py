import requests
from datetime import datetime
import uuid
from db_conn import get_connection  # Import the connection function

# Connect to MySQL
conn = get_connection()
cursor = conn.cursor()

# ----------------------
# CoinGecko API Parameters
# ----------------------
COINGECKO_API = "https://api.coingecko.com/api/v3/coins/markets"
params = {
    "vs_currency": "usd",
    "category": "meme-token",
    "order": "market_cap_desc",
    "per_page": 250,
    "page": 1,
    "sparkline": "false"
}

# ----------------------
# Fetch and Insert/Update Meme Tokens
# ----------------------
while True:
    response = requests.get(COINGECKO_API, params=params)
    data = response.json()
    if not data:
        break

    for coin in data:
        try:
            asset_id = str(uuid.uuid4())
            base_asset = coin['symbol'].upper()
            quote_asset = "USD"
            code = coin['symbol'].upper()
            name = coin['name']
            logo = coin.get('image') 
            volume = coin.get('total_volume') or 0
            market_cap = coin.get('market_cap') or 0
            current_price = coin.get('current_price') or 0
            high_price = coin.get('high_24h') or 0
            low_price = coin.get('low_24h') or 0
            price_change24 = coin.get('price_change_24h', 0) or 0
            open_price = current_price - price_change24
            close_price = current_price

            sql = """
            INSERT INTO bk_assets
            (Id, Asset_Type, Asset_Category, Base_Asset, Quote_Asset, Code, Name,
            Volume, Market_Capitalization, Last_Update, Current_Price, Open_Price, Close_Price,
            High_Price, Low_Price, Data_Source, Created_Date, Asset_Logo)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s, %s)
            ON DUPLICATE KEY UPDATE
            Current_Price=VALUES(Current_Price),
            Open_Price=VALUES(Open_Price),
            Close_Price=VALUES(Close_Price),
            High_Price=VALUES(High_Price),
            Low_Price=VALUES(Low_Price),
            Volume=VALUES(Volume),
            Market_Capitalization=VALUES(Market_Capitalization),
            Last_Update=VALUES(Last_Update)
            """

            values = (
                asset_id,
                "Crypto",
                "Meme Token",
                base_asset,
                quote_asset,
                code,
                name,
                volume,
                market_cap,
                datetime.now(),
                current_price,
                open_price,
                close_price,
                high_price,
                low_price,
                "CoinGecko",
                datetime.now(),
                logo
            )

            cursor.execute(sql, values)
            conn.commit()
            print(f"Inserted/Updated: {name} ({code})")
        except Exception as e:
            print(f"Error processing {coin.get('name')} ({coin.get('symbol')}): {e}")
            continue

    # Next page
    params['page'] += 1

cursor.close()
conn.close()
print("All meme tokens inserted/updated successfully!")

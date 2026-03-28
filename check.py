import requests
import os

URL = "https://www.apple.com/jp/shop/refurbished/iphone"

KEYWORDS = [
    "iPhone 16 Pro 128GB",
    "iPhone 16 Pro 256GB",
    "iPhone 16 Pro Max 256GB"
]

WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK")

headers = {
    "User-Agent": "Mozilla/5.0",
    "Accept-Language": "ja-JP,ja;q=0.9"
}


def check_stock():
    res = requests.get(URL, headers=headers)

    if res.status_code != 200:
        print("取得失敗:", res.status_code)
        return None

    text = res.text

    for k in KEYWORDS:
        if k in text:
            return k

    return None


def send_discord_embed(product_name):
    data = {
        "content": "@everyone 🚨 在庫復活！",  # メンション（不要なら削除）
        "embeds": [
            {
                "title": "📱 Apple整備済 在庫復活",
                "description": f"**{product_name}** が入荷しました",
                "url": URL,
                "color": 16711680,  # 赤
                "fields": [
                    {
                        "name": "モデル",
                        "value": product_name,
                        "inline": False
                    },
                    {
                        "name": "リンク",
                        "value": URL,
                        "inline": False
                    }
                ],
                "footer": {
                    "text": "Stock Monitor"
                }
            }
        ]
    }

    requests.post(WEBHOOK_URL, json=data)


# 実行
found = check_stock()

if found:
    print("在庫復活:", found)
    send_discord_embed(found)
else:
    print("在庫なし")
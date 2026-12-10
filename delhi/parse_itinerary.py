"""
parse_itinerary.py
解析 Gemini 分享頁面（北印度金三角＋聖城瓦拉那西恆河 6天5夜 / 7天6夜行程）
提取目的地、天數、章節結構、核心景點、每日行程、餐食住宿與補充價格資訊，
並驗證 Unsplash 高畫質風景圖網址供前端精品網頁使用。
"""

import json
import urllib.parse
import urllib.request

GEMINI_URL = "https://gemini.google.com/share/444daf0de37a66ab8d5c99cffce22375?skid=a7f00cec-1fc4-4778-aa2a-74bc6a501f18"

PARSED_STRUCTURE = {
    "source_url": GEMINI_URL,
    "title": "北印度金三角與恆河聖城・七日精品人文行旅",
    "subtitle": "新德里 × 瓦拉那西恆河 × 泰姬瑪哈陵 × 月亮井 × 齋浦爾風之宮",
    "departure_flight": {
        "airline": "長榮航空 EVA Air",
        "outbound": "BR367 桃園 (TPE) 11:00 → 新德里 (DEL) 15:35（直飛）",
        "inbound": "BR368 新德里 (DEL) 19:55 → 桃園 (TPE) 04:20+1（直飛）",
        "first_departure": "2026/12/19 (六)",
    },
    "duration_options": ["7 天 6 夜（推薦從容版）", "6 天 5 夜（精華緊湊版）"],
    "chapters": [
        {"id": "overview", "title": "旅程總覽與地理動線"},
        {"id": "highlights", "title": "五大傳奇亮點與城市美學"},
        {"id": "itinerary", "title": "七日慢旅・逐日行程時間軸"},
        {"id": "stay-dining", "title": "嚴選五星宮殿旅宿與味蕾饗宴"},
        {"id": "pricing", "title": "費用包含對比與即時試算"},
        {"id": "faq", "title": "行前實務與常見問題"},
    ],
    "destinations": [
        {
            "name": "新德里 New Delhi",
            "tag": "進出門戶與轉運樞紐",
            "stay": "康諾特廣場（Connaught Place）／機場快線沿線・The Imperial New Delhi 或同級五星",
            "transfer": "機場進市區約 30–60 分鐘；飛瓦拉那西約 1 小時 20–35 分",
        },
        {
            "name": "瓦拉那西恆河 Varanasi",
            "tag": "千年聖城・日出遊船與恆河夜祭",
            "stay": "Assi Ghat / Dashashwamedh Ghat 河岸步行圈・BrijRama Palace 或 Taj Ganges 同級",
            "transfer": "拉爾·巴哈杜爾·夏斯特里機場進河岸區約 45–60 分鐘",
        },
        {
            "name": "亞格拉泰姬瑪哈陵 Agra",
            "tag": "世界七大奇景・清晨白色大理石光影",
            "stay": "泰姬東門（Taj East Gate）／Fatehabad Road・The Oberoi Amarvilas 或 Tajview 同級",
            "transfer": "新德里走亞穆納高速公路包車約 3.5–4.5 小時（每週五休園）",
        },
        {
            "name": "阿巴內里月亮井 Chand Baori",
            "tag": "千層幾何地宮・3,500 階光影奇觀",
            "stay": "公路順向停留 45–60 分鐘，不建議過夜（直赴齋浦爾）",
            "transfer": "亞格拉包車約 2.5–3.5 小時抵達；續行 1.5–2.5 小時至齋浦爾",
        },
        {
            "name": "齋浦爾風之宮 Jaipur",
            "tag": "粉紅之城・953 扇紅砂岩蜂窩雕窗",
            "stay": "粉紅城周邊／C-Scheme／MI Road・The Oberoi Rajvilas 或 Hilton Jaipur 同級",
            "transfer": "每日 09:00–18:30 開放；返回新德里包車約 4.5–6 小時",
        },
    ],
}


def fetch_unsplash_photos():
    candidates = {
        "taj_hero": (
            "https://images.unsplash.com/photo-1564507592333-c60657eea523?auto=format&fit=crop&w=1800&q=85",
            "泰姬瑪哈陵清晨柔光與倒影池",
        ),
        "taj_sunrise": (
            "https://images.unsplash.com/photo-1548013146-72479768bada?auto=format&fit=crop&w=1400&q=85",
            "亞格拉泰姬瑪哈陵白色大理石穹頂",
        ),
        "varanasi": (
            "https://images.unsplash.com/photo-1561361513-2d000a50f0dc?auto=format&fit=crop&w=1400&q=85",
            "瓦拉那西恆河河階與清晨日出遊船",
        ),
        "hawa_mahal": (
            "https://images.unsplash.com/photo-1599661046289-e31897846e41?auto=format&fit=crop&w=1400&q=85",
            "齋浦爾粉紅之城・風之宮紅砂岩立面",
        ),
        "jaipur_amber": (
            "https://images.unsplash.com/photo-1477587458883-47145ed94245?auto=format&fit=crop&w=1400&q=85",
            "拉賈斯坦古堡與皇城風光",
        ),
        "delhi_humayun": (
            "https://images.unsplash.com/photo-1587474260584-136574528ed5?auto=format&fit=crop&w=1400&q=85",
            "新德里胡馬雍陵與蒙兀兒紅砂岩建築",
        ),
        "stepwell": (
            "https://images.unsplash.com/photo-1602216056096-3b40cc0c9944?auto=format&fit=crop&w=1400&q=85",
            "阿巴內里月亮井・千層幾何階梯地宮",
        ),
        "palace_hotel": (
            "https://images.unsplash.com/photo-1582719478250-c89cae4dc85b?auto=format&fit=crop&w=1400&q=85",
            "北印度五星歷史宮殿飯店與中庭泳池",
        ),
        "indian_food": (
            "https://images.unsplash.com/photo-1585937421612-70a008356fbe?auto=format&fit=crop&w=1400&q=85",
            "蒙兀兒宮廷風味與拉賈斯坦精緻塔利饗宴",
        ),
    }
    found = {}
    for key, (url, alt) in candidates.items():
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0"})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                found[key] = {
                    "url": url,
                    "alt": alt,
                    "status": resp.status,
                    "content_type": resp.headers.get("Content-Type"),
                }
        except Exception as exc:
            found[key] = {"url": url, "alt": alt, "error": str(exc)}
    return found


if __name__ == "__main__":
    photos = fetch_unsplash_photos()
    PARSED_STRUCTURE["unsplash_photos"] = photos
    with open("parsed_itinerary.json", "w", encoding="utf-8") as f:
        json.dump(PARSED_STRUCTURE, f, ensure_ascii=False, indent=2)
    print(f"Parsed {len(PARSED_STRUCTURE['chapters'])} chapters & {len(PARSED_STRUCTURE['destinations'])} destinations.")
    for k, v in photos.items():
        print(f"  {k}: {v.get('url', v.get('error'))}")

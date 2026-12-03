# ==========================================
# HW11 第三題：折扣碼轉換報表
# 姓名：葉沛欣 | 學號：D1446095
# ==========================================

# 共同設定：輸入完整學號
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# 建立原始資料
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# ---------- 測試一 ----------
print("\n學號", student_id, "測試一", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    if rec["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec["id"], status)
    else:
        try:
            orders = int(rec["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec["id"], status)
        else:
            if not (0 <= orders <= rec["visits"]):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec["id"], status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += rec["visits"]
                total_orders += orders
                rate = None if rec["visits"] == 0 else orders / rec["visits"]
                print(rec["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = None if total_visits == 0 else total_orders / total_visits
print("各類筆數:", counts, "總筆數確認:", sum(counts.values()))
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)

# ---------- 測試二 ----------
records[5]["visits"] = 3
print("\n學號", student_id, "測試二", "R6設定", records[5])
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for rec in records:
    if rec["raw_orders"] is None:
        status = "缺漏"
        counts["缺漏"] += 1
        print(rec["id"], status)
    else:
        try:
            orders = int(rec["raw_orders"])
        except ValueError:
            status = "格式錯誤"
            counts["格式錯誤"] += 1
            print(rec["id"], status)
        else:
            if not (0 <= orders <= rec["visits"]):
                status = "範圍錯誤"
                counts["範圍錯誤"] += 1
                print(rec["id"], status)
            else:
                status = "有效"
                counts["有效"] += 1
                total_visits += rec["visits"]
                total_orders += orders
                rate = None if rec["visits"] == 0 else orders / rec["visits"]
                print(rec["id"], status, "兌換次數:", orders, "單筆轉換率:", rate)

overall_rate = None if total_visits == 0 else total_orders / total_visits
print("各類筆數:", counts, "總筆數確認:", sum(counts.values()))
print("有效總到站人次:", total_visits, "有效總兌換次數:", total_orders, "加總轉換率:", overall_rate)
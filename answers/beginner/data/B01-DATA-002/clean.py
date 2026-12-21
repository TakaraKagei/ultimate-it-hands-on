"""売上のCSVを整えて（不正なデータを除き）、カテゴリーごとに集計するプログラム。

ETL の流れ：
    Extract（取り出す）  : read_rows で CSV を読む
    Transform（変える）  : clean_rows で不正なデータを除き、形を整える
    Load（書き出す）     : write_summary で集計結果を CSV に書く
"""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "data" / "sales.csv"
OUTPUT = HERE / "summary.csv"


def read_rows(path=INPUT):
    """CSVを読み、1行ずつ辞書にしたリストを返す。"""
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def clean_rows(rows):
    """不正なデータを除き、整えた行のリストを返す。

    - category の前後の空白を取り除く
    - quantity が整数でない行・1未満の行は除く
    - まったく同じ内容の行が2回以上あれば、2回目以降は除く
    - quantity と price は整数（int）にする
    """
    cleaned = []
    seen = set()  # すでに見た行を覚えておく
    for row in rows:
        category = row["category"].strip()

        # TODO 1: quantity が整数に変換できない行は、飛ばそう（continue）
        try:
            quantity = int(row["quantity"])
        except ValueError:
            continue

        # TODO 2: quantity が1未満の行は、飛ばそう
        if quantity < 1:
            continue

        key = (row["date"], row["store"], row["product"], category, quantity, row["price"])
        # TODO 3: key がすでに seen にあれば飛ばし、なければ seen に追加しよう
        if key in seen:
            continue
        seen.add(key)

        cleaned.append({
            "date": row["date"],
            "store": row["store"],
            "product": row["product"],
            "category": category,
            "quantity": quantity,
            "price": int(row["price"]),
        })
    return cleaned


def summarize(rows):
    """カテゴリーごとの売上金額（quantity × price）の合計を辞書で返す。"""
    totals = {}
    for row in rows:
        amount = row["quantity"] * row["price"]
        totals[row["category"]] = totals.get(row["category"], 0) + amount
    return totals


def write_summary(totals, path=OUTPUT):
    """集計結果を CSV に書き出す。"""
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["category", "sales"])
        for category, sales in sorted(totals.items()):
            writer.writerow([category, sales])


if __name__ == "__main__":
    rows = read_rows()
    cleaned = clean_rows(rows)
    print(f"読み込んだ行: {len(rows)} 行 → 整えた後: {len(cleaned)} 行")
    totals = summarize(cleaned)
    write_summary(totals)
    for category, sales in sorted(totals.items()):
        print(f"{category}: {sales} 円")
    print(f"{OUTPUT.name} に書き出しました")

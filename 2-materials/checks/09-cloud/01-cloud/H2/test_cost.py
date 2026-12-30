"""B01-CLOUD-001-H2 のチェック内容。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）


def load():
    spec = importlib.util.spec_from_file_location("cost", TARGET / "cost.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_1():
    """クラウドの料金"""
    m = load()
    assert m.cloud_monthly(1, 8) == 6000, f"1台・1日8時間なら 1×8×30×25 = 6000 円のはず（{m.cloud_monthly(1, 8)}）"
    assert m.cloud_monthly(2, 24) == 36000, "2台・24時間なら 36000 円のはず"
    assert m.cloud_monthly(3, 0) == 0, "使わなければ 0 円（従量課金）"


def test_2():
    """オンプレミスの費用"""
    m = load()
    assert m.onprem_monthly(1) == 15000, f"1台なら 360000÷36 + 5000 = 15000 円のはず（{m.onprem_monthly(1)}）"
    assert m.onprem_monthly(2) == 30000, "2台なら 30000 円のはず"


def test_3():
    """安いほうを選ぶ"""
    m = load()
    assert m.cheaper(1, 8) == "クラウド", "1台・8時間なら、クラウドのほうが安いはず"
    assert m.cheaper(2, 24) == "オンプレミス", "2台・24時間なら、オンプレミスのほうが安いはず"
    assert m.cheaper(1, 20) == "クラウド", "同じ金額（15000円）のときは クラウド を返そう"

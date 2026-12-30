"""B01-GIT-004 のチェック内容（クーポン割引の仕様）。

仕様：合計が5000円以上なら10%引き（1円未満は切り捨て）。キーはコードに書かない。
"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ["UITHO_TARGET"])          # 学習者のファイルがあるフォルダ
WORKSPACE = Path(os.environ["UITHO_WORKSPACE"])    # 作業フォルダ（1-workspace）
FILE = TARGET / "shopping.py"


def load():
    spec = importlib.util.spec_from_file_location("shopping", FILE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def coupon():
    module = load()
    assert hasattr(module, "apply_coupon"), "apply_coupon 関数がありません。レビューしてもらう変更（apply.py）を適用したか確認しよう"
    return module.apply_coupon


def test_1():
    """合計金額"""
    assert load().total_price([100, 200, 300]) == 600, "total_price が正しく合計できていません"


def test_2():
    """5000円以上は10パーセント引き"""
    f = coupon()
    assert f(10000) == 9000, "10000円は9000円になるはずです"
    assert f(5000) == 4500, f"仕様は「5000円以上」です。5000円ちょうどは4500円になるはずですが、{f(5000)} でした"


def test_3():
    """5000円未満は割引なし"""
    f = coupon()
    assert f(4999) == 4999, "4999円は割引されないはずです"


def test_4():
    """キーをコードに書いていない"""
    source = FILE.read_text(encoding="utf-8")
    assert "coupon-demo-key" not in source, "キー（秘密情報）がコードに直接書かれています。環境変数から読むようにしよう"

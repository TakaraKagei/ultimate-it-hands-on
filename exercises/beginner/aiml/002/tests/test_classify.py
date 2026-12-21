"""B01-AIML-002-H1 のチェック内容。scikit-learn が必要（pip install -r requirements-ml.txt）。"""

import importlib.util
import os
from pathlib import Path

TARGET = Path(os.environ.get("UITHO_TARGET", Path(__file__).resolve().parents[1] / "starter"))


def load():
    try:
        import sklearn  # noqa: F401
    except ImportError:
        raise AssertionError("scikit-learn が入っていません。pip install -r requirements-ml.txt を実行しよう")
    spec = importlib.util.spec_from_file_location("classify", TARGET / "classify.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def data():
    from sklearn.datasets import load_iris
    iris = load_iris()
    return iris.data, iris.target


def test_1_学習用とテスト用に分ける():
    m = load()
    result = m.split(*data())
    assert result is not None and len(result) == 4, "split は (X_train, X_test, y_train, y_test) の4つを返そう"
    X_train, X_test, y_train, y_test = result
    assert (len(X_train), len(X_test)) == (105, 45), f"学習用105件・テスト用45件のはずですが、{len(X_train)}件・{len(X_test)}件でした"


def test_2_学習する():
    m = load()
    X_train, X_test, y_train, y_test = m.split(*data())
    model = m.train(X_train, y_train)
    assert hasattr(model, "classes_"), "モデルが学習していません。model.fit(X_train, y_train) を書こう"


def test_3_テスト用データで評価する():
    from sklearn.metrics import accuracy_score
    m = load()
    X_train, X_test, y_train, y_test = m.split(*data())
    model = m.train(X_train, y_train)
    score = m.evaluate(model, X_test, y_test)
    assert score is not None, "evaluate が何も返していません。return を書こう"
    expected = accuracy_score(y_test, model.predict(X_test))
    assert abs(score - expected) < 1e-9, f"正解率が違います（{score}）。accuracy_score(y_test, 予測) の順で渡そう"
    assert score > 0.9, f"正解率が低すぎます（{score:.3f}）"

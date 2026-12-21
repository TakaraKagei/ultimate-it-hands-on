"""アヤメ（花）の測定値から、品種を分類するモデルを作るプログラム。

データ：scikit-learn に入っている Iris データセット（150件）
    特徴量：がくの長さ・がくの幅・花びらの長さ・花びらの幅（cm）
    正解（ラベル）：setosa / versicolor / virginica の3品種
"""

from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier


def split(data, target):
    """データを、学習用70%・テスト用30%に分けて
    (X_train, X_test, y_train, y_test) を返す。"""
    # TODO 1: train_test_split で分けよう（test_size=0.3、random_state=0）
    return train_test_split(data, target, test_size=0.3, random_state=0)


def train(X_train, y_train):
    """決定木のモデルを作り、学習させて返す。"""
    model = DecisionTreeClassifier(random_state=0)
    # TODO 2: model.fit で、学習用のデータを使って学習させよう
    model.fit(X_train, y_train)
    return model


def evaluate(model, X_test, y_test):
    """テスト用のデータで推論し、正解率（0〜1）を返す。"""
    # TODO 3: model.predict で推論し、accuracy_score(正解, 予測) で正解率を返そう
    predictions = model.predict(X_test)
    return accuracy_score(y_test, predictions)


def compare_depths(X_train, X_test, y_train, y_test, depths):
    """木の深さ（max_depth）を変えて学習し、(深さ, 学習用の正解率, テスト用の正解率) のリストを返す。"""
    # TODO 4: depths の1つずつについて、DecisionTreeClassifier(max_depth=深さ, random_state=0) を作って学習させよう。
    #         evaluate で学習用とテスト用の正解率を測り、results に追加しよう
    results = []
    for depth in depths:
        model = DecisionTreeClassifier(max_depth=depth, random_state=0)
        model.fit(X_train, y_train)
        results.append((depth, evaluate(model, X_train, y_train), evaluate(model, X_test, y_test)))
    return results


if __name__ == "__main__":
    iris = load_iris()
    X_train, X_test, y_train, y_test = split(iris.data, iris.target)
    print(f"学習用: {len(X_train)} 件、テスト用: {len(X_test)} 件")

    model = train(X_train, y_train)
    print(f"テスト用データでの正解率: {evaluate(model, X_test, y_test):.3f}")

    # どの品種を、どの品種と間違えたか（行：正解、列：モデルの答え）
    print("混同行列:")
    print(confusion_matrix(y_test, model.predict(X_test)))

    # 木の深さを変えて比べる
    print("深さ  学習用  テスト用")
    for depth, train_score, test_score in compare_depths(X_train, X_test, y_train, y_test, [1, 2, 3, 4]):
        print(f"{depth:>4}  {train_score:.3f}   {test_score:.3f}")

    # 新しい花を分類してみる（推論）
    new_flowers = [[5.0, 3.5, 1.4, 0.2], [6.5, 3.0, 5.5, 2.0]]
    for flower, label in zip(new_flowers, model.predict(new_flowers)):
        print(flower, "→", iris.target_names[label])

"""仮想環境に入っているパッケージの、ライセンスの一覧を作るプログラム。

pip で入れたパッケージには、名前・バージョン・ライセンスなどの「メタデータ」が付いています。
新しいパッケージは License-Expression に、古いパッケージは License や Classifier に書いています。
"""
import importlib.metadata
from pathlib import Path


def license_of(name):
    """パッケージのライセンス名を返す。分からなければ "不明"。"""
    meta = importlib.metadata.metadata(name)
    # TODO 1: meta.get("License-Expression") があればそれを返そう
    if meta.get("License-Expression"):
        return meta.get("License-Expression")
    # Classifier に "License :: OSI Approved :: MIT License" のように書かれていることもある
    classifiers = meta.get_all("Classifier")       # なければ None
    if classifiers is None:
        classifiers = []
    for classifier in classifiers:
        if classifier.startswith("License ::"):
            # TODO 2: いちばん最後の「 :: 」の後ろ（例：MIT License）を返そう
            return classifier.split(" :: ")[-1]
    if meta.get("License"):
        return meta.get("License")
    return "不明"


def read_requirements(path):
    """requirements.txt から、パッケージ名のリストを返す（# の行と空の行は飛ばす）。"""
    names = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # TODO 3: "pytest==9.2.0" から "pytest" だけを取り出して names に足そう（"==" で分ける）
        names.append(line.split("==")[0])
    return names


if __name__ == "__main__":
    print(f"{'パッケージ':<14}{'バージョン':<12}ライセンス")
    for name in read_requirements("../requirements.txt"):
        print(f"{name:<14}{importlib.metadata.version(name):<12}{license_of(name)}")

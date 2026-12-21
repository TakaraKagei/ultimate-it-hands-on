"""クラウドの代表的なサービスを、小さく作って仕組みを確かめるプログラム。

1. オブジェクトストレージ（S3 など）：「キー（名前）」で「データ」を出し入れする倉庫
2. ロードバランサー：届いたリクエストを、複数のサーバーに順番に振り分ける
"""
from pathlib import Path


class ObjectStorage:
    """フォルダを使って、オブジェクトストレージをまねる。キーの「/」は、ただの文字として扱う。"""

    def __init__(self, folder):
        self.folder = Path(folder)       # データを置くフォルダ
        self.folder.mkdir(parents=True, exist_ok=True)

    def _path(self, key):
        return self.folder / key.replace("/", "__")     # キーをファイル名にする（「/」を置き換える）

    def put(self, key, data):
        """キーに、データ（文字列）を保存する。同じキーなら上書きする。"""
        # TODO 1: self._path(key) のファイルに data を書き込もう（write_text、encoding="utf-8"）
        self._path(key).write_text(data, encoding="utf-8")

    def get(self, key):
        """キーのデータを返す。なければ KeyError を起こす。"""
        path = self._path(key)
        if not path.exists():
            raise KeyError(key)
        return path.read_text(encoding="utf-8")

    def list(self, prefix=""):
        """prefix で始まるキーを、名前順のリストで返す。"""
        keys = [p.name.replace("__", "/") for p in self.folder.iterdir()]
        # TODO 2: keys のうち prefix で始まるものだけを、名前順（sorted）に並べて返そう
        return sorted(k for k in keys if k.startswith(prefix))


class LoadBalancer:
    """リクエストを、動いているサーバーへ順番に振り分ける（ラウンドロビン）。"""

    def __init__(self, servers):
        self.servers = list(servers)     # 振り分け先のサーバーの名前のリスト
        self.down = set()            # 止まっているサーバー（ヘルスチェックに失敗したもの）
        self.position = 0                # 次に使うサーバーの番号

    def mark_down(self, server):
        self.down.add(server)

    def next_server(self):
        """次に使うサーバーを返す。止まっているサーバーは飛ばす。すべて止まっていれば None。"""
        for _ in range(len(self.servers)):
            # TODO 3: 今の位置のサーバーを取り出し、位置を1つ進める（最後まで行ったら0に戻る：% を使う）。
            #         そのサーバーが止まっていなければ、それを返す
            server = self.servers[self.position]
            self.position = (self.position + 1) % len(self.servers)
            if server not in self.down:
                return server
        return None


if __name__ == "__main__":
    storage = ObjectStorage("09-cloud/02-services/bucket")
    storage.put("photos/2026/cat.txt", "ねこの写真（のつもり）")
    storage.put("photos/2026/dog.txt", "いぬの写真（のつもり）")
    storage.put("docs/memo.txt", "メモ")
    print("photos/ で始まるキー：", storage.list("photos/"))
    print("cat の中身：", storage.get("photos/2026/cat.txt"))

    lb = LoadBalancer(["サーバーA", "サーバーB", "サーバーC"])
    print("\n6回のリクエスト：", [lb.next_server() for _ in range(6)])
    lb.mark_down("サーバーB")
    print("Bが止まった後：", [lb.next_server() for _ in range(4)])

"""Web フレームワークの心臓部「ルーター」を自分で作る。

Flask の @app.route("/notes/<id>") のように、フレームワークは
「メソッドとパスの形」と「呼び出す関数」の対応表を持っていて、届いたリクエストに合う関数を探して呼びます。
"""


class Router:
    def __init__(self):
        self.routes = []                     # (メソッド, パスの形, 関数) のリスト

    def add(self, method, pattern, func):
        self.routes.append((method, pattern, func))

    def route(self, method, pattern):
        """@router.route("GET", "/notes") のように書くためのデコレーター（完成済み）。"""
        def register(func):
            self.add(method, pattern, func)
            return func
        return register

    @staticmethod
    def match(pattern, path):
        """パスがパスの形に合えば、{} の部分を取り出した辞書を、合わなければ None を返す。

        例：match("/notes/{id}", "/notes/3") → {"id": "3"}
            match("/notes/{id}", "/users/3") → None
        """
        p_parts = pattern.strip("/").split("/")
        a_parts = path.strip("/").split("/")
        if len(p_parts) != len(a_parts):
            return None
        params = {}
        for p, a in zip(p_parts, a_parts):
            # TODO 1: p が "{id}" のような形なら、params["id"] = a とする。
            #         そうでなければ、p と a が同じときだけ合う（違えば None を返す）
            if p.startswith("{") and p.endswith("}"):
                params[p[1:-1]] = a
            elif p != a:
                return None
        return params

    def dispatch(self, method, path):
        """リクエストに合う関数を呼び、(ステータスコード, 結果) を返す。"""
        path_found = False
        for r_method, pattern, func in self.routes:
            params = self.match(pattern, path)
            if params is None:
                continue
            path_found = True
            # TODO 2: メソッドも合えば、関数に params を渡して呼び（func(**params)）、(200, 結果) を返そう
            if r_method == method:
                return 200, func(**params)
        # TODO 3: パスは合ったがメソッドが違えば 405、パスが1つも合わなければ 404 を返そう
        return (405, "Method Not Allowed") if path_found else (404, "Not Found")


router = Router()
NOTES = {"1": "牛乳を買う", "2": "宿題をする"}


@router.route("GET", "/notes")
def list_notes():
    return NOTES


@router.route("GET", "/notes/{note_id}")
def get_note(note_id):
    return NOTES.get(note_id, "（ありません）")


if __name__ == "__main__":
    for method, path in [("GET", "/notes"), ("GET", "/notes/2"), ("DELETE", "/notes/2"), ("GET", "/users")]:
        print(f"{method:<6} {path:<10} → {router.dispatch(method, path)}")

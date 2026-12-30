"""サーバーレスの API の中身。どのクラウドでも同じように使える部分を、このファイルにまとめる。

HTTP のメソッド・パス・クエリを受け取り、ステータスコードと、返す辞書の組を返す。
"""
import json
import math

ROUTES = ["/", "/add", "/echo"]


def parse_number(text):
    """文字列を数にする。整数なら int、小数なら float。数でなければ None を返す。"""
    try:
        value = float(text)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(value):        # inf や nan は JSON にできないので、数として扱わない
        return None
    if value.is_integer():             # 2.0 のように小数点以下が0なら、int にする
        return int(value)
    return value


def handle(method, path, params):
    """リクエストを処理して、ステータスコードと、返す辞書の組を返す。"""
    # TODO 1: GET 以外のメソッドなら、405 と、error に「GET だけに対応しています」を入れた辞書を返す
    if method != "GET":
        return 405, {"error": "GET だけに対応しています"}
    # TODO 2: パスが "/" なら、200 と、message（あいさつの文）と routes（ROUTES）を入れた辞書を返す
    if path == "/":
        return 200, {"message": "こんにちは、サーバーレス！", "routes": ROUTES}
    # TODO 3: "/add" なら、params の "a" と "b" を parse_number で数にし、a・b・sum（合計）を入れた辞書を返す。
    #         どちらかが None なら、400 と、error にエラーの説明を入れた辞書を返す
    if path == "/add":
        a = parse_number(params.get("a"))
        b = parse_number(params.get("b"))
        if a is None or b is None:
            return 400, {"error": "a と b に数を指定してください"}
        return 200, {"a": a, "b": b, "sum": a + b}
    # TODO 4: "/echo" なら、params の "text"（なければ空の文字列）と、その文字数（length）を入れた辞書を返す
    if path == "/echo":
        text = params.get("text", "")
        return 200, {"text": text, "length": len(text)}
    # TODO 5: どれでもなければ、404 と、error に「見つかりません：」とパスをつなげた文を入れた辞書を返す
    return 404, {"error": f"見つかりません：{path}"}


def to_json(body):
    """辞書を JSON の文字列にする（日本語は、そのまま残す）。"""
    return json.dumps(body, ensure_ascii=False)


if __name__ == "__main__":
    requests = [
        ("GET", "/", {}),
        ("GET", "/add", {"a": "2", "b": "3.5"}),
        ("GET", "/add", {"a": "2", "b": "abc"}),
        ("GET", "/echo", {"text": "クラウド"}),
        ("POST", "/", {}),
        ("GET", "/nothing", {}),
    ]
    for method, path, params in requests:
        status, body = handle(method, path, params)
        print(status, method, path, to_json(body))

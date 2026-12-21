"""Cloud Run functions の入口。届いた HTTP リクエストを、api_core の handle に渡す。"""
import functions_framework

from api_core import handle, to_json


@functions_framework.http
def api(request):
    """Flask のリクエストを受け取り、本文・ステータスコード・ヘッダーの3つの組を返す。"""
    # TODO 1: 関数の1行上に @functions_framework.http を書く（HTTP で呼ばれる関数だと伝える）。
    #         メソッドは request.method、パスは request.path、クエリは request.args.to_dict() で取り出し、handle に渡す
    status, body = handle(request.method, request.path, request.args.to_dict())
    print(f"{request.method} {request.path} -> {status}")       # print したものは、ログ（Cloud Logging）に残る
    # TODO 2: to_json(body) の文字列、status、ヘッダーの辞書の3つを、この順に並べて返す
    # ヒント：ヘッダーの辞書では、Content-Type を "application/json; charset=utf-8" にする
    return to_json(body), status, {"Content-Type": "application/json; charset=utf-8"}

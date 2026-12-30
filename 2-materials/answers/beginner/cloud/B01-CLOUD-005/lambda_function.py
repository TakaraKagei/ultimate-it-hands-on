"""AWS Lambda の入口。関数URLから届いたイベントを、api_core の handle に渡す。"""
from api_core import handle, to_json


def lambda_handler(event, context):
    """関数URLのイベントを受け取り、HTTP のレスポンスを表す辞書を返す。"""
    # TODO 1: メソッドは event["requestContext"]["http"]["method"]、パスは event["rawPath"] から取り出す。
    #         クエリは event.get("queryStringParameters") で、クエリがないときは None なので {} にする
    method = event["requestContext"]["http"]["method"]
    path = event["rawPath"]
    params = event.get("queryStringParameters")
    if params is None:
        params = {}
    status, body = handle(method, path, params)
    print(f"{method} {path} -> {status}")       # print したものは、ログ（CloudWatch Logs）に残る
    # TODO 2: "statusCode"（status）・"headers"・"body" の3つを持つ辞書を返す
    # ヒント：headers の Content-Type は "application/json; charset=utf-8"。body は to_json(body) の文字列
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json; charset=utf-8"},
        "body": to_json(body),
    }


if __name__ == "__main__":
    # 関数URLから届くイベントのうち、使う部分だけをまねたもの
    event = {
        "rawPath": "/add",
        "queryStringParameters": {"a": "2", "b": "3"},
        "requestContext": {"http": {"method": "GET"}},
    }
    print(lambda_handler(event, None))

---
id: B01-VIRT-003
title: Dockerfileを書こう
level: 初級
area: 仮想化・コンテナ
required: true
time_min: 50
cost: 無料（Docker Desktopは条件あり）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "Docker Docs：Dockerfile reference"
    url: "https://docs.docker.com/reference/dockerfile/"
---

# Dockerfileを書こう

!!! warning "未検証"

    `docker build`と`docker run`の手順は、制作時の確認環境にDockerがなかったため、実行して確かめていません。Dockerfileの書き方の確認（`check.py`）は、Dockerがなくても実行できます。

## このページでできるようになること

- Dockerfileが何のためのファイルか説明できる
- 自分のアプリを動かすDockerfileを書ける
- イメージを作って、コンテナとして動かせる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `08-virt/03-dockerfile/Dockerfile` | 自分で作る（`B01-VIRT-003-H1`） |
| `08-virt/03-dockerfile/app.py` | 自分で作る（`B01-VIRT-003-H1`） |
| `08-virt/03-dockerfile/layers.py` | 自分で作る（`B01-VIRT-003-H2`） |

## まずイメージをつかもう

前のレッスンでは、ほかの人が作ったイメージを使いました。自分のアプリを入れたイメージを作るには、**Dockerfile**という「イメージの作り方（レシピ）」を書きます。

```mermaid
flowchart LR
  D["Dockerfile<br>作り方のレシピ"] -- "docker build" --> I["イメージ<br>my-api"]
  I -- "docker run" --> C["コンテナ"]
  I -- "docker push" --> R[("レジストリ")]
```

## 仕組みを知ろう

### Dockerfileの主な命令

| 命令 | 意味 | 例 |
|---|---|---|
| `FROM` | もとにするイメージ | `FROM python:3.14-slim` |
| `WORKDIR` | コンテナの中の作業フォルダ | `WORKDIR /app` |
| `COPY` | パソコンのファイルをイメージにコピー | `COPY app.py .` |
| `RUN` | イメージを作るときに実行するコマンド | `RUN pip install -r requirements.txt` |
| `EXPOSE` | 使うポートの目印 | `EXPOSE 8000` |
| `CMD` | コンテナを起動したときに実行するコマンド | `CMD ["python", "app.py"]` |

上から順に実行されて、イメージができあがります。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Dockerfile | イメージの作り方を書いたファイル |
| ☆Docker Compose | 複数のコンテナの組み合わせを、1つのファイルで管理する道具 |

## コードを読もう

**作るファイル：** `08-virt/03-dockerfile/app.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 08-virt/03-dockerfile
touch 08-virt/03-dockerfile/app.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。

```python title="08-virt/03-dockerfile/app.py"
"""コンテナの中で動かす、小さなAPIサーバー。

GET / に {"message": "コンテナの中から、こんにちは"} を返す。
"""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

HOST = "0.0.0.0"  # コンテナの外からの接続も受け付ける
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps({"message": "コンテナの中から、こんにちは"}, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    print(f"{HOST}:{PORT} で待ち受けています", flush=True)
    HTTPServer((HOST, PORT), Handler).serve_forever()
```

`08-virt/03-dockerfile/app.py`は、WEB-003と同じしくみの小さなAPIサーバーです。1か所だけ違うところがあります。

```python
HOST = "0.0.0.0"  # コンテナの外からの接続も受け付ける
PORT = 8000
```

!!! question "読んで説明しよう　`B01-VIRT-003-Q1`"

    WEB-003のサーバーは`127.0.0.1`で待ち受けていました。`127.0.0.1`は「自分自身」だけを表すアドレスです。

    コンテナの中のサーバーが`127.0.0.1`で待ち受けていたら、`-p 8000:8000`でポートをつないでも、パソコンのブラウザからアクセスできません。なぜでしょうか。

## 自分で書いてみよう　`B01-VIRT-003-H1`

**作るファイル：** `08-virt/03-dockerfile/Dockerfile`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 08-virt/03-dockerfile
touch 08-virt/03-dockerfile/Dockerfile
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```dockerfile title="08-virt/03-dockerfile/Dockerfile"
# app.py を動かすコンテナイメージの作り方

# TODO 1: もとにするイメージとして、python:3.14-slim を指定しよう
# ← ここを自分で書く

# コンテナの中の作業フォルダを /app にする
WORKDIR /app

# TODO 2: app.py を、コンテナの作業フォルダにコピーしよう
# ヒント：COPY コピー元 コピー先（コピー先の「.」は作業フォルダ）
# ← ここを自分で書く

# このコンテナは8000番ポートを使う、という目印
EXPOSE 8000

# TODO 3: コンテナを起動したときに実行するコマンド「python app.py」を書こう
# ヒント：CMD ["コマンド", "引数"]
# ← ここを自分で書く
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：もとにするイメージとして`python:3.14-slim`を指定する
- TODO 2：`app.py`を作業フォルダにコピーする
- TODO 3：起動するコマンド`python app.py`を書く

Dockerがなくても、書き方は確かめられます。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-VIRT-003-H1
```

## 結果を確認しよう

```text
✅ 1 書きかけが残っていない
✅ 2 もとにするイメージ
✅ 3 app.pyをコピーしている
✅ 4 起動するコマンド

合格：4/4。Claudeと答え合わせをしてみよう。
```

## 動かしてみよう（Dockerがある場合）

```bash
docker build -t my-api 08-virt/03-dockerfile
docker run -d --name my-api -p 8000:8000 my-api
curl http://localhost:8000/
```

`-t my-api`は、作ったイメージに`my-api`という名前を付けるオプションです。最後の引数は、Dockerfileがあるフォルダです。

**確認：** `{"message": "コンテナの中から、こんにちは"}`と表示されれば成功です。

!!! warning "8000番ポートについて"

    教材サイト（`zensical serve`）を起動していると、8000番ポートが使われています。その場合は、`-p 8001:8000`のようにパソコン側のポートを変えて、`curl http://localhost:8001/`にアクセスします。

!!! question "考えてみよう　`B01-VIRT-003-Q2`"

    この`my-api`イメージを、チームの別の人のパソコンやサーバーでも動かしたいとき、どうすればよいでしょうか。「レジストリ」という言葉を使って説明してください。

## 層（レイヤー）の仕組みをコードで確かめよう　`B01-VIRT-003-H2`

`docker build`は、Dockerfileの命令を上から順に実行し、命令ごとに**層（レイヤー）**を作って保存します。2回目のビルドでは、前と同じ命令で、使うファイルも変わっていなければ、保存した層をそのまま使います（**キャッシュ**）。

ただし、ある層を作り直すと、**それより下の層は、すべて作り直し**になります。層は、上の層の上に積み重なっているからです。

この規則を、Pythonで書いて確かめます。Dockerがなくても動きます。

**作るファイル：** `08-virt/03-dockerfile/layers.py`（作業フォルダ`1-workspace`の中）

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 08-virt/03-dockerfile
touch 08-virt/03-dockerfile/layers.py
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`や「ここを自分で書く」の部分は、説明を読んで自分で考えて書きます。

```python title="08-virt/03-dockerfile/layers.py"
"""Docker のビルドで、どの層（レイヤー）が作り直しになるかを計算するプログラム。

Docker は Dockerfile の命令を上から順に実行し、命令ごとに「層」を作って保存（キャッシュ）します。
次のビルドでは、前と同じ命令で、使うファイルも変わっていなければ、保存した層をそのまま使います。
ただし、ある層を作り直すと、それより下の層は、すべて作り直しになります（上の層の上に積み重なっているため）。
"""


def uses_changed_file(instruction, changed):
    """命令が、変更されたファイルを使うかを返す。COPY の命令だけがファイルを使うとする。"""
    parts = instruction.split()
    if parts[0] != "COPY":
        return False
    sources = parts[1:-1]                 # COPY 元1 元2 … 先 の「元」の部分
    # TODO 1: sources に "." がある（全部コピーする）か、changed のファイルが sources にあれば True
    return ...


def rebuild_steps(instructions, changed):
    """作り直しになる命令の番号（0から）のリストを返す。"""
    result = []
    rebuilding = False
    for i, instruction in enumerate(instructions):
        # TODO 2: まだ作り直しが始まっていなくても、この命令が変更されたファイルを使うなら、作り直しが始まる。
        #         作り直しが始まったら、それより下の命令は、すべて作り直しにする
        ...
    return result


GOOD = [  # 先に必要なパッケージだけを入れ、アプリのコードは最後にコピーする
    "FROM python:3.14-slim",
    "WORKDIR /app",
    "COPY requirements.txt .",
    "RUN pip install -r requirements.txt",
    "COPY app.py .",
    'CMD ["python", "app.py"]',
]
BAD = [  # 最初に全部コピーしてから、パッケージを入れる
    "FROM python:3.14-slim",
    "WORKDIR /app",
    "COPY . .",
    "RUN pip install -r requirements.txt",
    'CMD ["python", "app.py"]',
]

if __name__ == "__main__":
    for name, dockerfile in [("よい順番", GOOD), ("よくない順番", BAD)]:
        steps = rebuild_steps(dockerfile, ["app.py"])
        print(f"{name}：app.py だけを変えたとき、作り直す命令")
        for i in steps:
            print(f"  {i}: {dockerfile[i]}")
        slow = any(dockerfile[i].startswith("RUN pip") for i in steps)
        print(f"  → パッケージの入れ直し：{'あり（遅い）' if slow else 'なし（速い）'}\n")
```

骨組みの`...`の部分を、自分で書きます。

- TODO 1：`COPY`の命令が、変更されたファイルを使うか（`.`は「全部」）
- TODO 2：作り直しが始まったら、それより下はすべて作り直し

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python check.py B01-VIRT-003-H2
python 08-virt/03-dockerfile/layers.py
```

```text
よい順番：app.py だけを変えたとき、作り直す命令
  4: COPY app.py .
  5: CMD ["python", "app.py"]
  → パッケージの入れ直し：なし（速い）

よくない順番：app.py だけを変えたとき、作り直す命令
  2: COPY . .
  3: RUN pip install -r requirements.txt
  4: CMD ["python", "app.py"]
  → パッケージの入れ直し：あり（遅い）
```

**確認：** `check.py`で3/3になり、2つの順番で結果が違えば成功です。

!!! question "考えてみよう　`B01-VIRT-003-Q3`"

    Dockerfileでは、「`requirements.txt`だけを先にコピーして`pip install`し、アプリのコードは最後にコピーする」書き方がよく使われます。上の結果をもとに、その理由を説明してください。

## Claudeと答え合わせしよう

```text
B01-VIRT-003-Q1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - Dockerfileはイメージの作り方のレシピ。`FROM`で始まり、上から順に実行される
    - `docker build`でイメージを作り、`docker run`でコンテナとして動かす
    - コンテナの中のサーバーは、`0.0.0.0`で待ち受けないと外からアクセスできない

## 片付け

```bash
docker stop my-api
docker rm my-api
docker rmi my-api
```

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `COPY failed: file not found` | `docker build`の最後に、Dockerfileがあるフォルダを指定したか |
| アクセスできない | `-p`を付けたか。サーバーが`0.0.0.0`で待ち受けているか。`docker logs`を見る |

!!! next "次のレベル"

    中級では、イメージを小さく安全に作る工夫（マルチステージビルドなど）や、Docker Composeを学びます。

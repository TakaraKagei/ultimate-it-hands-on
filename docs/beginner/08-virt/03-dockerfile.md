---
id: B01-VIRT-003
title: Dockerfileを書こう
level: 初級
area: 仮想化・コンテナ
required: true
time_min: 30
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

`exercises/beginner/virt/003/starter/app.py`は、WEB-003と同じしくみの小さなAPIサーバーです。1か所だけ違うところがあります。

```python
HOST = "0.0.0.0"  # コンテナの外からの接続も受け付ける
PORT = 8000
```

!!! question "読んで説明しよう　`B01-VIRT-003-Q1`"

    WEB-003のサーバーは`127.0.0.1`で待ち受けていました。`127.0.0.1`は「自分自身」だけを表すアドレスです。

    コンテナの中のサーバーが`127.0.0.1`で待ち受けていたら、`-p 8000:8000`でポートをつないでも、パソコンのブラウザからアクセスできません。なぜでしょうか。

## 自分で書いてみよう　`B01-VIRT-003-H1`

`exercises/beginner/virt/003/starter/Dockerfile`の`____`を書き換えます。

- TODO 1：もとにするイメージとして`python:3.14-slim`を指定する
- TODO 2：`app.py`を作業フォルダにコピーする
- TODO 3：起動するコマンド`python app.py`を書く

Dockerがなくても、書き方は確かめられます。

```bash
cd ~/ultimate-it-hands-on
source .venv/bin/activate
python exercises/beginner/virt/003/check.py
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
docker build -t my-api exercises/beginner/virt/003/starter
docker run -d --name my-api -p 8000:8000 my-api
curl http://localhost:8000/
```

`-t my-api`は、作ったイメージに`my-api`という名前を付けるオプションです。最後の引数は、Dockerfileがあるフォルダです。

**確認：** `{"message": "コンテナの中から、こんにちは"}`と表示されれば成功です。

!!! warning "8000番ポートについて"

    教材サイト（`zensical serve`）を起動していると、8000番ポートが使われています。その場合は、`-p 8001:8000`のようにパソコン側のポートを変えて、`curl http://localhost:8001/`にアクセスします。

!!! question "考えてみよう　`B01-VIRT-003-Q2`"

    この`my-api`イメージを、チームの別の人のパソコンやサーバーでも動かしたいとき、どうすればよいでしょうか。「レジストリ」という言葉を使って説明してください。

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

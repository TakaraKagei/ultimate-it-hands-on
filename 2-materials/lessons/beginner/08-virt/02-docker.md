---
id: B01-VIRT-002
title: Dockerでコンテナを動かそう
level: 初級
area: 仮想化・コンテナ
required: true
time_min: 35
cost: 無料（Docker Desktopは条件あり）
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "Docker Docs：docker container run"
    url: "https://docs.docker.com/reference/cli/docker/container/run/"
  - title: "Docker Docs：Install Docker Desktop on Mac"
    url: "https://docs.docker.com/desktop/setup/install/mac-install/"
  - title: "Docker Docs：Install Docker Engine on Ubuntu"
    url: "https://docs.docker.com/engine/install/ubuntu/"
  - title: "Docker Docs：Docker Desktop license agreement"
    url: "https://docs.docker.com/subscription/desktop-license/"
---

# Dockerでコンテナを動かそう

!!! info "確認した環境"

    このページのコマンドと表示例は、macOS（Apple Silicon）のDocker 29.5で実行して確かめています。Docker Desktop以外の環境（Colimaなど）でも、同じコマンドが使えます。

## このページでできるようになること

- Dockerでイメージを取得し、コンテナを起動・停止・削除できる
- ポートを公開して、コンテナの中のWebサーバーにアクセスできる
- `docker logs`で、起動しないコンテナの原因を調べられる

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

!!! mydiagram "今回の構成図"

    08章の最初に描いた自分の構成図（`08-virt/01-virtualization/architecture.drawio`）を開いて、横に置こう。

    - 今回動かすのは、図の「レジストリ → イメージ → nginxのコンテナ」と、ブラウザからの道です
    - 図の矢印に、使うコマンド（docker pull、docker run -p 8080:80）を書きこもう

## まずイメージをつかもう

**Docker**は、コンテナを作って動かすための代表的な道具です。

```mermaid
flowchart LR
  R[("レジストリ<br>Docker Hub")] -- "docker pull" --> I["イメージ<br>（パソコンの中）"]
  I -- "docker run" --> C["コンテナ<br>（動いている）"]
  C -- "docker stop" --> S["停止したコンテナ"]
  S -- "docker rm" --> X["削除"]
```

## 仕組みを知ろう

### よく使うコマンド

```bash title="一般形"
docker run [オプション] イメージ   # イメージからコンテナを作って起動する（なければ自動で取得）
docker ps [-a]                     # 動いているコンテナの一覧（-a を付けると、停止したものも）
docker images                      # パソコンにあるイメージの一覧
docker logs コンテナ               # コンテナが出力したログを表示する
docker stop コンテナ               # コンテナを停止する
docker rm コンテナ                 # 停止したコンテナを削除する
docker rmi イメージ                # イメージを削除する
```

`コンテナ`の所には、コンテナの名前かID、`イメージ`の所には、イメージの名前（`nginx`など）を書きます。`docker run`のよく使うオプションは、次のとおりです。

```bash title="一般形"
docker run -d --name コンテナの名前 -p パソコンのポート:コンテナのポート イメージ
```

### ポートの公開

コンテナは、パソコンとは別の小さな環境なので、コンテナの中のポートには、そのままでは外からアクセスできません。`-p パソコンのポート:コンテナのポート`で、つなぎます。

```mermaid
flowchart LR
  B["ブラウザ<br>localhost:8080"] --> P["パソコンの<br>8080番"]
  P -- "-p 8080:80" --> C["コンテナの<br>80番（nginx）"]
```

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>Docker | コンテナを作って動かすための代表的な道具 |
| ☆Docker Hub | Docker社が運営する、代表的なレジストリ |

## 準備：Dockerを入れる

=== "macOS"

    [Docker Desktop](https://docs.docker.com/desktop/setup/install/mac-install/)をインストールして起動します。

=== "Windows（WSL2）"

    Windowsに[Docker Desktop](https://docs.docker.com/desktop/)をインストールし、設定の「Resources」→「WSL integration」で、使っているUbuntuを有効にします。

=== "Linux"

    [Docker Engine](https://docs.docker.com/engine/install/ubuntu/)を、公式の手順でインストールします。

!!! info "Docker Desktopの料金"

    Docker Desktopは、個人利用・教育・小規模な会社（従業員250人未満かつ年間売上1,000万ドル未満）などでは無料です。大きな組織で仕事として使う場合は、有料の契約が必要です（2026年12月時点）。

インストールできたか確かめます。

```bash
docker --version
```

## やってみよう　`B01-VIRT-002-H1`

### STEP 1：はじめてのコンテナ

```bash
docker run hello-world
```

**確認：** `Hello from Docker!`を含むメッセージが表示されれば成功です。イメージがなければ、Docker Hubから自動でダウンロードされます。

```bash
docker ps -a
docker images
```

**確認：** `docker ps -a`に`hello-world`のコンテナが`Exited`（終了）として、`docker images`に`hello-world`のイメージが表示されれば成功です。メッセージを表示し終えたので、コンテナは終了しています。

### STEP 2：Webサーバーのコンテナを動かす

```bash
docker run -d --name my-web -p 8080:80 nginx
```

| オプション | 意味 |
|---|---|
| `-d` | 裏で動かす（ターミナルをすぐ使えるように） |
| `--name my-web` | コンテナに名前を付ける |
| `-p 8080:80` | パソコンの8080番を、コンテナの80番につなぐ |

ブラウザで <http://localhost:8080> を開くか、次を実行します。

```bash
curl -I http://localhost:8080
```

**確認：** ブラウザに「Welcome to nginx!」と表示されるか、`curl`で`200 OK`が返れば成功です。

```bash
docker logs my-web
```

**確認：** アクセスの記録（ログ）が表示されれば成功です。

!!! question "考えてみよう　`B01-VIRT-002-Q1`"

    `-p 8080:80`を付けずに`docker run -d --name my-web2 nginx`で起動したら、<http://localhost:8080>にアクセスできるでしょうか。理由も考えてください。

### STEP 3：止めて、消す

```bash
docker stop my-web
docker rm my-web
docker ps -a
```

**確認：** `docker ps -a`の一覧から`my-web`が消えていれば成功です。

## エラーを読んでみよう　`B01-VIRT-002-R1`

次のコマンドで、Pythonのコンテナを動かしてみます。

```bash
docker run --name broken-app python:3.14-slim python /app/main.py
```

すぐに終わってしまいます。

```bash
docker ps -a
docker logs broken-app
```

`docker ps -a`の`STATUS`は`Exited (2)`のようになり、ログには次のように表示されるはずです。

```text
python: can't open file '/app/main.py': [Errno 2] No such file or directory
```

!!! question "調べてみよう　`B01-VIRT-002-R1`"

    1. このコンテナは、なぜすぐに終了したのでしょうか。ログの意味を説明してください。
    2. `python:3.14-slim`のイメージの中に、あなたの`main.py`が入っていないのはなぜでしょうか。
    3. `main.py`をコンテナの中に入れるには、どうすればよさそうでしょうか。（次のレッスンにつながります）

## Claudeと答え合わせしよう

```text
B01-VIRT-002-R1
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - `docker run`でイメージからコンテナを作って起動する
    - コンテナの中のポートは、`-p`でパソコンのポートとつなぐ
    - 動かないコンテナは、`docker ps -a`で状態を、`docker logs`で原因を調べる

## 片付け

使ったコンテナとイメージを削除します。

```bash
docker rm broken-app
docker ps -a
docker rmi hello-world nginx python:3.14-slim
```

`docker ps -a`に残っているコンテナがあれば、`docker rm 名前`で削除してから、`docker rmi`を実行します。イメージは数百MBあるので、使わないものは消しておきましょう。

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktopを起動したか |
| `port is already allocated` | 8080番を別のコンテナやアプリが使っていないか（WEB-003と同じ） |
| `Conflict. The container name "/my-web" is already in use` | 同じ名前のコンテナが残っている。`docker rm my-web`で消す |

!!! next "次のレベル"

    中級では、ボリュームでデータを残す方法や、コンテナどうしのネットワークを学びます。

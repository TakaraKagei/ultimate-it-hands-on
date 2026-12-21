# app.py を動かすコンテナイメージの作り方

# TODO 1: もとにするイメージとして、python:3.14-slim を指定しよう
FROM python:3.14-slim

# コンテナの中の作業フォルダを /app にする
WORKDIR /app

# TODO 2: app.py を、コンテナの作業フォルダにコピーしよう
# ヒント：COPY コピー元 コピー先（コピー先の「.」は作業フォルダ）
COPY app.py .

# このコンテナは8000番ポートを使う、という目印
EXPOSE 8000

# TODO 3: コンテナを起動したときに実行するコマンド「python app.py」を書こう
# ヒント：CMD ["コマンド", "引数"]
CMD ["python", "app.py"]

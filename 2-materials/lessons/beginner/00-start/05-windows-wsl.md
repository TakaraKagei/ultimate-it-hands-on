---
id: B01-START-005
title: 付録：WindowsでWSL2を準備する
level: 初級
area: 学習の始め方
required: false
time_min: 20
cost: 無料
env: [Windows]
checked: 2026-12-21
sources:
  - title: "Microsoft Learn: Install WSL"
    url: "https://learn.microsoft.com/ja-jp/windows/wsl/install"
---

# 付録：WindowsでWSL2を準備する

このページは、Windowsを使っている人だけが対象です。macOSやLinuxの人は読まなくて大丈夫です。

## このページでできるようになること

- Windowsの中でLinux（Ubuntu）を動かせる
- VS CodeからLinuxのターミナルを使える

## このレッスンで使うファイル

このレッスンでは、作業フォルダ（`1-workspace`）のファイルは使いません。

## まずイメージをつかもう

**WSL2**（Windows Subsystem for Linux 2）は、Windowsの中でLinuxを動かす仕組みです。

ITの現場では、サーバーやクラウドの多くがLinuxで動いています。この教材のコマンドもLinux向けに書いてあります。WSL2を使えば、Windowsのパソコンでも同じコマンドで学習できます。

```mermaid
flowchart LR
  W["Windows"] --> L["WSL2の中の<br>Linux（Ubuntu）"]
  V["VS Code"] -. "接続" .-> L
```

## やってみよう

### STEP 1：WSL2をインストールする

1. スタートメニューで「PowerShell」を探し、右クリックして「管理者として実行」を選ぶ。
2. 次のコマンドを実行する。`wsl --install`は、WSL2と、Linuxの一種（Ubuntu）を入れるコマンドです。

```powershell
wsl --install
```

終わったら、パソコンを再起動します。

このコマンドで、WSL2とUbuntu（Linuxの一種）がインストールされます。Windows 10（バージョン2004以降）またはWindows 11が必要です。

### STEP 2：Linuxのユーザーを作る

再起動後、Ubuntuの画面が開きます（開かなければ、スタートメニューで「Ubuntu」を探して起動します）。

ユーザー名とパスワードを決めて入力します。パスワードは入力しても画面に表示されませんが、正しく入力されています。

!!! warning "注意"

    このパスワードは、あとで`sudo`というコマンドを使うときに必要です。忘れないようにしてください。

**確認：** `ユーザー名@パソコン名:~$`のような表示が出れば成功です。

### STEP 3：VS CodeとWSLをつなぐ

1. Windows側にVS Codeをインストールする。
2. VS Codeの拡張機能から「WSL」（Microsoft製）をインストールする。
3. VS Codeの左下の青いボタンを押し、「WSLへの接続」を選ぶ。

**確認：** 左下に「WSL: Ubuntu」と表示されれば成功です。この状態で開いたターミナルは、Linuxのターミナルです。

!!! warning "注意：作業はLinux側のフォルダで"

    教材は、Linuxのホームディレクトリ（`~`）にCloneしてください。Windowsのフォルダ（`/mnt/c/...`）で作業すると、動作が遅くなったり、うまく動かなかったりすることがあります。

## 次に進む

準備ができたら、[学習に使う道具をそろえよう](02-tools.md)に進みます。コマンドは、すべてWSLのターミナルで実行します。

!!! essential "ここが大事"

    - WSL2は、Windowsの中でLinuxを動かす仕組み
    - この教材のコマンドは、WSL2のターミナルで実行する
    - 教材はLinux側のホームディレクトリ（`~`）に置く

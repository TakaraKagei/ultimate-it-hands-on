# 用語辞典

初級編の各レッスンの「覚えておく言葉」をまとめたページです。詳しい説明は、「学ぶページ」のレッスンで確認しましょう。

- <span class="term-star">★</span> 説明できる：自分の言葉で説明できるようにする用語
- ☆ 聞いたことがある：名前と大まかな位置づけが分かればよい用語

このページは `tools/build_glossary.py` で自動で作っています。直接編集せず、各レッスンの表を直してください。

## 00 学習の始め方

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>ファイル（File） | データをひとまとまりで保存したもの | [学習に使う道具をそろえよう](../beginner/00-start/02-tools.md) |
| <span class="term-star">★</span>フォルダ / ディレクトリ | ファイルを入れる入れ物 | [学習に使う道具をそろえよう](../beginner/00-start/02-tools.md) |
| <span class="term-star">★</span>拡張子（Extension） | ファイルの種類を表す、名前の最後の部分 | [学習に使う道具をそろえよう](../beginner/00-start/02-tools.md) |
| <span class="term-star">★</span>ターミナル（Terminal） | 文字の命令でパソコンを操作する画面 | [学習に使う道具をそろえよう](../beginner/00-start/02-tools.md) |
| <span class="term-star">★</span>リポジトリ（Repository） | ファイルと変更の記録をまとめて保存する場所 | [教材を自分のパソコンに取ってこよう](../beginner/00-start/03-fork-clone.md) |
| ☆Fork（フォーク） | GitHub上で、他の人のリポジトリを自分のアカウントにコピーすること | [教材を自分のパソコンに取ってこよう](../beginner/00-start/03-fork-clone.md) |
| ☆Clone（クローン） | GitHubのリポジトリを、自分のパソコンにコピーすること | [教材を自分のパソコンに取ってこよう](../beginner/00-start/03-fork-clone.md) |

## 01 コンピュータ基礎

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>CPU | 命令を実行する、コンピュータの頭脳 | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>コア（Core） | CPUの中で計算をする部分。多いほど同時に作業できる | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>メモリ（RAM） | 作業中のデータを置く場所。速いが電源を切ると消える | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>ストレージ（SSD/HDD） | データを長く保存する場所。電源を切っても残る | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>GPU | 同じ計算を大量に同時にこなす部品。画像処理やAIで使う | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>OS | 部品を管理し、アプリが使えるようにする基本ソフト | [コンピュータの部品と役割](../beginner/01-comp/01-parts.md) |
| <span class="term-star">★</span>ビット（bit） | 0か1を表す、データの最小単位 | [0と1でデータを表す](../beginner/01-comp/02-binary.md) |
| <span class="term-star">★</span>バイト（byte） | 8ビットのまとまり。256通りを表せる | [0と1でデータを表す](../beginner/01-comp/02-binary.md) |
| <span class="term-star">★</span>2進数 | 0と1だけで数を表す方法 | [0と1でデータを表す](../beginner/01-comp/02-binary.md) |
| <span class="term-star">★</span>文字コード | 文字と番号を対応させるルール | [文字コードと文字化け](../beginner/01-comp/03-encoding.md) |
| ☆Unicode | 世界中の文字に番号を付けた共通の表 | [文字コードと文字化け](../beginner/01-comp/03-encoding.md) |
| ☆UTF-8 | Unicodeの番号を0と1で保存する方式。現在の標準 | [文字コードと文字化け](../beginner/01-comp/03-encoding.md) |

## 02 OS・Linux

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>カーネル（Kernel） | OSの中心で、部品を直接管理する部分 | [OSの役割とLinux](../beginner/02-os/01-os.md) |
| <span class="term-star">★</span>シェル（Shell） | 打ったコマンドを読み取ってOSに伝えるプログラム | [OSの役割とLinux](../beginner/02-os/01-os.md) |
| ☆GUI / CLI | 画面のボタンで操作する方法 / 文字のコマンドで操作する方法 | [OSの役割とLinux](../beginner/02-os/01-os.md) |
| <span class="term-star">★</span>ファイルシステム | ファイルを木の形で整理して保存する仕組み | [ファイルとパスを操作しよう](../beginner/02-os/02-files.md) |
| <span class="term-star">★</span>パス（Path） | ファイルやディレクトリの場所を表す道順 | [ファイルとパスを操作しよう](../beginner/02-os/02-files.md) |
| <span class="term-star">★</span>絶対パス / 相対パス | `/`から書く道順 / 今いる場所から書く道順 | [ファイルとパスを操作しよう](../beginner/02-os/02-files.md) |
| <span class="term-star">★</span>ユーザー（User） | コンピュータを使う人ごとのアカウント | [権限とユーザー](../beginner/02-os/03-permissions.md) |
| <span class="term-star">★</span>権限（Permission） | 誰がファイルに何をしてよいかの決まり | [権限とユーザー](../beginner/02-os/03-permissions.md) |
| ☆グループ（Group） | ユーザーをまとめたもの。まとめて権限を与えられる | [権限とユーザー](../beginner/02-os/03-permissions.md) |
| <span class="term-star">★</span>プロセス（Process） | 実行中のプログラム | [プロセス・環境変数・ログ](../beginner/02-os/04-process.md) |
| <span class="term-star">★</span>環境変数 | OSやシェルが覚えている名前と値の組 | [プロセス・環境変数・ログ](../beginner/02-os/04-process.md) |
| <span class="term-star">★</span>ログ（Log） | プログラムが残す、出来事の記録 | [プロセス・環境変数・ログ](../beginner/02-os/04-process.md) |
| <span class="term-star">★</span>パッケージマネージャー | ソフトウェアのインストールなどをまとめて行う道具 | [プロセス・環境変数・ログ](../beginner/02-os/04-process.md) |
| ☆スレッド（Thread） | 1つのプロセスの中で、同時に進む作業の流れ | [プロセス・環境変数・ログ](../beginner/02-os/04-process.md) |

## 03 ネットワーク

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>クライアント / サーバー | サービスを頼む側 / 提供する側 | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>LAN / WAN | 狭い範囲のネットワーク / 広い範囲のネットワーク | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>パケット（Packet） | 送るために小さく分けたデータ | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>プロトコル（Protocol） | 通信の決まりごと | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>TCP/IP | インターネットで使われる一連のプロトコル | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>ルーター（Router） | ネットワークの間でパケットをリレーする機器 | [ネットワークの全体像](../beginner/03-net/01-overview.md) |
| <span class="term-star">★</span>IPアドレス | ネットワーク上の機器の番号（住所） | [IPアドレスとDNS](../beginner/03-net/02-ip-dns.md) |
| <span class="term-star">★</span>ドメイン（Domain） | `example.com`のような、覚えやすい名前 | [IPアドレスとDNS](../beginner/03-net/02-ip-dns.md) |
| <span class="term-star">★</span>DNS | ドメイン名をIPアドレスに変える仕組み | [IPアドレスとDNS](../beginner/03-net/02-ip-dns.md) |
| ☆IPv4 / IPv6 | 今広く使われる形式 / 番号をもっと多く作れる新しい形式 | [IPアドレスとDNS](../beginner/03-net/02-ip-dns.md) |
| <span class="term-star">★</span>ポート（Port） | サーバーの中のどのアプリ宛てかを区別する番号 | [TCP・UDPとポート](../beginner/03-net/03-tcp-port.md) |
| <span class="term-star">★</span>TCP | 届いたか確認する、確実な送り方 | [TCP・UDPとポート](../beginner/03-net/03-tcp-port.md) |
| <span class="term-star">★</span>UDP | 確認しない、速くて軽い送り方 | [TCP・UDPとポート](../beginner/03-net/03-tcp-port.md) |
| <span class="term-star">★</span>HTTP | ブラウザとWebサーバーのやり取りの決まりごと | [HTTPとHTTPS](../beginner/03-net/04-http.md) |
| <span class="term-star">★</span>HTTPリクエスト / HTTPレスポンス | クライアントからの依頼 / サーバーからの返事 | [HTTPとHTTPS](../beginner/03-net/04-http.md) |
| <span class="term-star">★</span>HTTPS | TLSで暗号化したHTTP | [HTTPとHTTPS](../beginner/03-net/04-http.md) |
| <span class="term-star">★</span>TLS | 通信を暗号化し、相手が本物か確かめる仕組み | [HTTPとHTTPS](../beginner/03-net/04-http.md) |
| <span class="term-star">★</span>ファイアウォール（Firewall） | 通してよい通信だけを通す門番 | [HTTPとHTTPS](../beginner/03-net/04-http.md) |
| ☆VPN | 離れた場所から、暗号化した道で社内などのネットワークにつなぐ仕組み | [HTTPとHTTPS](../beginner/03-net/04-http.md) |

## 04 プログラミング・コンピュータサイエンス

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>プログラム（Program） | コンピュータへの作業の手順書 | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>ソースコード（Source code） | 人間がプログラミング言語で書いたプログラムの文章 | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>変数（Variable） | 値に付ける名前。名前付きの箱 | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>インタプリタ（Interpreter） | ソースコードを読みながら、少しずつ実行する仕組み | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>コンパイラ（Compiler） | 実行する前に、ソースコードをCPUが実行できる形に変換する仕組み | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>例外・エラー（Exception / Error） | プログラムを実行できなくなったときに出る知らせ | [はじめてのプログラムを読もう](../beginner/04-prog/01-first-program.md) |
| <span class="term-star">★</span>条件分岐（if） | 条件によって、実行する処理を変えること | [条件分岐とループ](../beginner/04-prog/02-if-loop.md) |
| <span class="term-star">★</span>ループ（for / while） | 同じ処理をくり返すこと | [条件分岐とループ](../beginner/04-prog/02-if-loop.md) |
| <span class="term-star">★</span>インデント（Indent） | 行の先頭の字下げ。Pythonではまとまりを表す | [条件分岐とループ](../beginner/04-prog/02-if-loop.md) |
| ☆True / False | 条件が正しい / 正しくないことを表す値 | [条件分岐とループ](../beginner/04-prog/02-if-loop.md) |
| ☆and / or / not | 条件を「かつ」「または」「ではない」で組み合わせる書き方 | [条件分岐とループ](../beginner/04-prog/02-if-loop.md) |
| <span class="term-star">★</span>型（Type） | 値の種類。整数・文字列・リストなど | [リストと辞書](../beginner/04-prog/03-list-dict.md) |
| <span class="term-star">★</span>リスト（List） | 複数の値を順番に並べたもの。1つ1つの値を要素という | [リストと辞書](../beginner/04-prog/03-list-dict.md) |
| ☆要素（Element） | リストなどに入っている1つ1つの値 | [リストと辞書](../beginner/04-prog/03-list-dict.md) |
| <span class="term-star">★</span>辞書（Dictionary） | キーと値を組にしたもの | [リストと辞書](../beginner/04-prog/03-list-dict.md) |
| ☆データ構造 | データを扱いやすく並べる形。リストや辞書もその1つ | [リストと辞書](../beginner/04-prog/03-list-dict.md) |
| <span class="term-star">★</span>関数（Function） | 処理に名前を付けて、何度でも使えるようにしたもの | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| <span class="term-star">★</span>引数 / 戻り値 | 関数に渡す値 / 関数が返す結果 | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| <span class="term-star">★</span>ライブラリ（Library） | 他の人が作った、便利な関数などのまとまり | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| <span class="term-star">★</span>仮想環境（venv） | プロジェクトごとの専用のPython置き場 | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| ☆パッケージ（Package） | インストールできる形にまとめたライブラリ | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| ☆lambda（ラムダ） | `lambda 引数: 式`で作る、名前のない小さな関数 | [関数とエラー、仮想環境](../beginner/04-prog/04-function.md) |
| <span class="term-star">★</span>アルゴリズム（Algorithm） | 問題を解くための手順 | [アルゴリズムと計算量](../beginner/04-prog/05-algorithm.md) |
| <span class="term-star">★</span>計算量 | データが増えたとき、手間がどのくらい増えるか | [アルゴリズムと計算量](../beginner/04-prog/05-algorithm.md) |
| ☆探索 | たくさんのデータの中から目的のものを探すこと | [アルゴリズムと計算量](../beginner/04-prog/05-algorithm.md) |
| ☆ソート（Sort） | データを決まった順番に並べ替えること | [アルゴリズムと計算量](../beginner/04-prog/05-algorithm.md) |
| <span class="term-star">★</span>テスト（Test） | プログラムが正しく動くかを確かめること・そのプログラム | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| <span class="term-star">★</span>単体テスト（Unit test） | 関数などの小さな部品を1つずつ確かめるテスト | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| <span class="term-star">★</span>デバッグ（Debug） | 不具合の原因を探して直すこと | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| <span class="term-star">★</span>要件 | 作るものに求められること | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| ☆assert | 「この条件が正しいはず」と確かめる命令 | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| ☆リリース（Release） | 作ったものを公開して使ってもらうこと | [テストと開発の流れ](../beginner/04-prog/06-test.md) |
| ☆設計（design） | 作るものの形（関数の名前・受け取るもの・返すもの・すること）を、書く前に決めたもの | [設計からプログラムを書こう](../beginner/04-prog/07-from-design.md) |
| ☆docstring | 関数やファイルの最初に書く、何をするかの説明の文字列（`"""…"""`） | [設計からプログラムを書こう](../beginner/04-prog/07-from-design.md) |
| <span class="term-star">★</span>クラス（Class） | データと、それを扱う関数をまとめた「型」 | [クラスとデコレーター](../beginner/04-prog/08-class.md) |
| <span class="term-star">★</span>インスタンス（Instance） | クラスから作った1つ1つの実物 | [クラスとデコレーター](../beginner/04-prog/08-class.md) |
| <span class="term-star">★</span>メソッド（Method） | クラスの中に書いた関数。`インスタンス.メソッド()`で呼ぶ | [クラスとデコレーター](../beginner/04-prog/08-class.md) |
| ☆属性（Attribute） | インスタンスが持つデータ。`self.items`のように書く | [クラスとデコレーター](../beginner/04-prog/08-class.md) |
| ☆継承（Inheritance） | 親のクラスの動きを引き継いで、新しいクラスを作ること | [クラスとデコレーター](../beginner/04-prog/08-class.md) |
| <span class="term-star">★</span>デコレーター（Decorator） | 関数を受け取って関数を返す関数。`@`で`def`の上に書く | [クラスとデコレーター](../beginner/04-prog/08-class.md) |

## 05 Git・GitHub

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>Git | ファイルの変更を記録する道具 | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| <span class="term-star">★</span>GitHub | Gitのリポジトリを預けて共有するWebサービス | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| <span class="term-star">★</span>コミット（Commit） | 変更を1つの記録として保存すること・その記録 | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| <span class="term-star">★</span>ローカル / リモート | 自分のパソコン / インターネット上のサーバー | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| ☆作業ツリー（Working Tree） | 今、編集しているファイル | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| ☆ステージ（Staging Area） | 次のコミットに入れる変更を置く場所 | [Gitで変更を記録しよう](../beginner/05-git/01-commit.md) |
| <span class="term-star">★</span>ブランチ（Branch） | 履歴を枝分かれさせて、別の作業を進める仕組み | [ブランチとマージ](../beginner/05-git/02-branch.md) |
| <span class="term-star">★</span>マージ（Merge） | ブランチの変更を合流させること | [ブランチとマージ](../beginner/05-git/02-branch.md) |
| <span class="term-star">★</span>コンフリクト（Conflict） | 同じ場所を別々に変えたために、自動で合流できない状態 | [ブランチとマージ](../beginner/05-git/02-branch.md) |
| <span class="term-star">★</span>Fork / Clone | GitHub上で自分のアカウントにコピー / パソコンにコピー | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| <span class="term-star">★</span>Push / Pull | ローカルの変更をリモートに送る / リモートの変更を取ってくる | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| <span class="term-star">★</span>プルリクエスト（Pull Request） | ブランチの変更を取り込んでもらうお願い | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| <span class="term-star">★</span>Issue | やること・不具合・質問などを記録するメモ | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| ☆Fetch | リモートの変更を取ってくるが、まだ合流させないこと | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| ☆GitHub Actions | GitHubで決めた作業を自動で実行する仕組み | [GitHubとプルリクエスト](../beginner/05-git/03-pull-request.md) |
| <span class="term-star">★</span>レビュー（Review） | 変更をほかの人が読んで、問題がないか確かめること | [コードレビューと最初のセキュリティ](../beginner/05-git/04-review.md) |
| <span class="term-star">★</span>秘密情報 | パスワードやAPIキーなど、他人に知られてはいけない情報 | [コードレビューと最初のセキュリティ](../beginner/05-git/04-review.md) |
| ☆.gitignore | Gitで記録しないファイルを書いておくファイル | [コードレビューと最初のセキュリティ](../beginner/05-git/04-review.md) |
| ☆.env | 秘密情報などの設定を書いておくファイル。Gitには記録しない | [コードレビューと最初のセキュリティ](../beginner/05-git/04-review.md) |

## 06 Web・アプリケーション

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>Web | インターネット上で、ページやデータをHTTPでやり取りする仕組み | [Webの仕組み](../beginner/06-web/01-web.md) |
| <span class="term-star">★</span>ブラウザ（Browser） | Webページを表示するアプリ | [Webの仕組み](../beginner/06-web/01-web.md) |
| <span class="term-star">★</span>Webサーバー | リクエストを受けて、ページやデータを返すプログラム | [Webの仕組み](../beginner/06-web/01-web.md) |
| <span class="term-star">★</span>フロントエンド / バックエンド | 利用者が操作する画面側 / サーバーで処理する側 | [Webの仕組み](../beginner/06-web/01-web.md) |
| <span class="term-star">★</span>URL | Web上の場所を表す住所 | [Webの仕組み](../beginner/06-web/01-web.md) |
| ☆静的サイト | 用意したファイルをそのまま返すサイト | [Webの仕組み](../beginner/06-web/01-web.md) |
| <span class="term-star">★</span>HTML | Webページの中身と構造を表す言語 | [HTML・CSS・JavaScript](../beginner/06-web/02-html.md) |
| <span class="term-star">★</span>CSS | Webページの見た目を決める言語 | [HTML・CSS・JavaScript](../beginner/06-web/02-html.md) |
| <span class="term-star">★</span>JavaScript | ブラウザの中で動き、ページに動きを付ける言語 | [HTML・CSS・JavaScript](../beginner/06-web/02-html.md) |
| ☆SPA | ページを切り替えずに、JavaScriptで画面を書き換えるWebアプリ | [HTML・CSS・JavaScript](../beginner/06-web/02-html.md) |
| <span class="term-star">★</span>API | プログラムどうしがやり取りするための窓口・決まり | [APIとJSON](../beginner/06-web/03-api.md) |
| <span class="term-star">★</span>JSON | データを文字で表す形式。APIでよく使う | [APIとJSON](../beginner/06-web/03-api.md) |
| <span class="term-star">★</span>HTTPリクエスト / レスポンス | クライアントからのお願い / サーバーからの返事 | [APIとJSON](../beginner/06-web/03-api.md) |
| <span class="term-star">★</span>ステータスコード | レスポンスの結果を表す番号（200、404など） | [APIとJSON](../beginner/06-web/03-api.md) |
| ☆REST | URLとメソッドで操作を表すAPIの設計の考え方 | [APIとJSON](../beginner/06-web/03-api.md) |

## 07 データベース

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>データベース（Database） | データを整理して保存し、取り出すための仕組み | [データベースとSQLの基本](../beginner/07-db/01-sql.md) |
| <span class="term-star">★</span>リレーショナルデータベース（RDB） | データを表で管理し、表どうしを関係付けるデータベース | [データベースとSQLの基本](../beginner/07-db/01-sql.md) |
| <span class="term-star">★</span>テーブル・行（レコード）・列（カラム） | 表 / 1件分のデータ / データの項目 | [データベースとSQLの基本](../beginner/07-db/01-sql.md) |
| <span class="term-star">★</span>主キー（Primary Key） | 行を1つに決めるための列 | [データベースとSQLの基本](../beginner/07-db/01-sql.md) |
| <span class="term-star">★</span>SQL | データベースに命令する言葉 | [データベースとSQLの基本](../beginner/07-db/01-sql.md) |
| <span class="term-star">★</span>CRUD | データの基本操作。追加・読み取り・更新・削除 | [データを変更する・表をつなぐ](../beginner/07-db/02-crud-join.md) |
| <span class="term-star">★</span>JOIN | 複数の表を、条件でつないで取り出すこと | [データを変更する・表をつなぐ](../beginner/07-db/02-crud-join.md) |
| ☆外部キー（Foreign Key） | 別の表の主キーを指す列 | [データを変更する・表をつなぐ](../beginner/07-db/02-crud-join.md) |
| <span class="term-star">★</span>インデックス（Index） | 検索を速くするための索引 | [インデックス・トランザクション・NoSQL](../beginner/07-db/03-index-nosql.md) |
| <span class="term-star">★</span>トランザクション（Transaction） | 複数の操作を「全部成功か全部取り消し」にする仕組み | [インデックス・トランザクション・NoSQL](../beginner/07-db/03-index-nosql.md) |
| <span class="term-star">★</span>NoSQL | 表の形にこだわらない、RDB以外のデータベース | [インデックス・トランザクション・NoSQL](../beginner/07-db/03-index-nosql.md) |
| ☆キー・バリュー型 | キーと値の組で保存するNoSQL | [インデックス・トランザクション・NoSQL](../beginner/07-db/03-index-nosql.md) |
| ☆ドキュメント型 | JSONのようなデータを保存するNoSQL | [インデックス・トランザクション・NoSQL](../beginner/07-db/03-index-nosql.md) |

## 08 仮想化・コンテナ

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>仮想化 | 1台のコンピュータの上で、複数の環境を独立して動かす技術 | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| <span class="term-star">★</span>仮想マシン（VM） | ソフトウェアで作ったコンピュータまるごと | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| <span class="term-star">★</span>コンテナ（Container） | アプリと必要なものだけを箱詰めして動かす仕組み | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| <span class="term-star">★</span>イメージ（Image） | コンテナの元になるひな形 | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| <span class="term-star">★</span>レジストリ（Registry） | イメージの保管場所 | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| ☆ハイパーバイザー | 仮想マシンを動かすための仕組み | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| ☆ホストOS / ゲストOS | もとのコンピュータのOS / 仮想マシンの中のOS | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| ☆コンテナランタイム | コンテナを動かすためのソフトウェア | [仮想化とコンテナ](../beginner/08-virt/01-virtualization.md) |
| <span class="term-star">★</span>Docker | コンテナを作って動かすための代表的な道具 | [Dockerでコンテナを動かそう](../beginner/08-virt/02-docker.md) |
| ☆Docker Hub | Docker社が運営する、代表的なレジストリ | [Dockerでコンテナを動かそう](../beginner/08-virt/02-docker.md) |
| <span class="term-star">★</span>Dockerfile | イメージの作り方を書いたファイル | [Dockerfileを書こう](../beginner/08-virt/03-dockerfile.md) |
| ☆Docker Compose | 複数のコンテナの組み合わせを、1つのファイルで管理する道具 | [Dockerfileを書こう](../beginner/08-virt/03-dockerfile.md) |

## 09 クラウド

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>クラウドコンピューティング | インターネット越しに、ITの資源を必要な分だけ借りて使う仕組み | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>オンプレミス | 自社でサーバーなどを持って運用すること | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>IaaS / PaaS / SaaS | 基盤を借りる / 実行環境を借りる / 完成したアプリを使う | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>リージョン（Region） | クラウドのデータセンターがある地域 | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>従量課金 | 使った分だけ料金を払う仕組み | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>共有責任モデル | 安全を守る責任を、事業者と利用者で分け合う考え方 | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| ☆アベイラビリティゾーン | リージョンの中の、独立したデータセンター群 | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| ☆スケーリング | 使う量に合わせて、資源を増やしたり減らしたりすること | [クラウドとは](../beginner/09-cloud/01-cloud.md) |
| <span class="term-star">★</span>仮想サーバー | クラウドで借りる仮想マシン | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| <span class="term-star">★</span>オブジェクトストレージ | ファイルを大量に保存できる、クラウドのストレージ | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| <span class="term-star">★</span>マネージドサービス | 管理の手間を事業者が引き受けるサービス | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| <span class="term-star">★</span>サーバーレス | サーバーを意識せず、呼ばれたときだけプログラムが動く仕組み | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| ☆ブロックストレージ | 仮想サーバーにつなぐディスクのようなストレージ | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| ☆VPC | クラウドの中の、自分専用のネットワーク | [クラウドの主なサービス](../beginner/09-cloud/02-services.md) |
| <span class="term-star">★</span>SDK | プログラムからサービスを使うための、ライブラリなどのまとまり | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| <span class="term-star">★</span>認証情報 | 「誰が操作しているか」をクラウドに示す情報 | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| <span class="term-star">★</span>リージョン | クラウドのデータセンターがある地域。東京・大阪・アイオワなど | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| ☆アクセスキー | 長い期間使える認証情報。漏れると、他人に使われてしまう | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| ☆ETag | S3がオブジェクトごとに付ける値。小さなファイルではMD5と同じになる | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| ☆ドライラン（Dry run） | 実際には変更せず、何が起きるかだけを表示すること | [発展：CLIとSDKでクラウドのストレージを操作しよう](../beginner/09-cloud/04-cli-sdk.md) |
| <span class="term-star">★</span>エンドポイント | APIを呼び出すときの、URLなどの宛先 | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |
| <span class="term-star">★</span>ハンドラー（Handler） | リクエストやイベントが届いたときに、呼ばれる関数 | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |
| ☆関数URL | Lambdaの関数に付ける、専用のHTTPSのURL | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |
| ☆実行ロール | Lambdaの関数が、ほかのサービスを使うときの権限 | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |
| ☆サービスアカウント | 人ではなく、プログラムが使うためのGoogle Cloudのアカウント | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |
| ☆コールドスタート | しばらく呼ばれていない関数を、準備から始めるため、最初の呼び出しが遅くなること | [発展：サーバーレスでAPIを公開しよう](../beginner/09-cloud/05-serverless.md) |

## 10 DevOps・CI/CD・IaC

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>DevOps | 開発と運用が協力し、自動化で速く安全に届ける考え方 | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>CI | 変更のたびに、自動でビルドとテストをすること | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>CD | 合格した変更を、いつでも・自動で公開できるようにすること | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>パイプライン | ビルド・テスト・デプロイを順番に自動で進める流れ | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>ビルド（Build） | ソースコードを、動かせる形にすること | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>デプロイ（Deploy） | 作ったものを、サーバーなどに置いて使えるようにすること | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| <span class="term-star">★</span>開発・テスト・本番環境 | 作る場所 / 確かめる場所 / 利用者が使う場所 | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| ☆Artifact | ビルドでできた成果物（イメージやファイルなど） | [DevOpsとCI/CD](../beginner/10-devops/01-cicd.md) |
| ☆ワークフロー（Workflow） | 自動で実行する手順を書いたYAMLファイル | [GitHub Actionsでテストを自動化しよう](../beginner/10-devops/02-actions.md) |
| <span class="term-star">★</span>IaC | インフラの構成をコードで書いて管理する考え方 | [IaCとTerraformを読もう](../beginner/10-devops/03-iac.md) |
| ☆Terraform | 代表的なIaCの道具 | [IaCとTerraformを読もう](../beginner/10-devops/03-iac.md) |
| ☆構成管理 | サーバーの中の設定（ソフトのインストールなど）を自動でそろえること | [IaCとTerraformを読もう](../beginner/10-devops/03-iac.md) |
| ☆Ansible | 代表的な構成管理の道具 | [IaCとTerraformを読もう](../beginner/10-devops/03-iac.md) |

## 11 セキュリティ

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>機密性・完全性・可用性 | 見てよい人だけ見られる・正しい・使いたいときに使える | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>認証（Authentication） | 本人かどうか確かめること | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>認可（Authorization） | 何をしてよいか決めること | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>最小権限 | 必要な権限だけを与える考え方 | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>脆弱性（Vulnerability） | ソフトウェアの、安全上の弱点 | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>パッチ（Patch） | 脆弱性や不具合を直す更新 | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>バックアップ（Backup） | データのコピーを別の場所に取っておくこと | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>フィッシング（Phishing） | 偽のメールやサイトで、情報を入力させる攻撃 | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| ☆WAF | Webアプリへの怪しいリクエストを止める仕組み | [セキュリティの基本](../beginner/11-sec/01-basics.md) |
| <span class="term-star">★</span>暗号化 | 鍵を使って、データを読めない形にすること | [暗号化とハッシュ](../beginner/11-sec/02-crypto.md) |
| <span class="term-star">★</span>ハッシュ（Hash） | データから決まった長さの値を計算すること。元に戻せない | [暗号化とハッシュ](../beginner/11-sec/02-crypto.md) |
| <span class="term-star">★</span>証明書（Certificate） | 接続先が本物であることを、信頼できる機関が保証するもの | [暗号化とハッシュ](../beginner/11-sec/02-crypto.md) |
| ☆復号 | 暗号化したデータを、鍵で元に戻すこと | [暗号化とハッシュ](../beginner/11-sec/02-crypto.md) |
| ☆ソルト（Salt） | ハッシュにする前に足す、人ごとに違うランダムな値 | [暗号化とハッシュ](../beginner/11-sec/02-crypto.md) |
| ☆SQLインジェクション | 入力にSQLを混ぜて、データベースを不正に操作する攻撃 | [安全でないコードをレビューしよう](../beginner/11-sec/03-review.md) |
| ☆プレースホルダー | SQLの中で、あとから値を入れる場所（`?`） | [安全でないコードをレビューしよう](../beginner/11-sec/03-review.md) |
| <span class="term-star">★</span>ライセンス（OSS） | ソフトウェアなどを使ってよい条件 | [ITと法律・ルール](../beginner/11-sec/04-law.md) |
| <span class="term-star">★</span>個人情報 | 生きている個人について、その人が誰か分かる情報 | [ITと法律・ルール](../beginner/11-sec/04-law.md) |
| ☆著作権 | 作品を作った人が持つ、使い方を決める権利 | [ITと法律・ルール](../beginner/11-sec/04-law.md) |

## 12 運用・監視・SRE

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>運用 | システムを動かし続ける仕事 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>監視（Monitoring） | システムの状態を常に見守ること | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>ログ / メトリクス | 出来事の記録 / 数値で表した状態 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>アラート（Alert） | 問題が起きたことを担当者に知らせること | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>障害・インシデント | システムが正しく動かなくなること・その出来事 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>可用性 / レイテンシ | 使える時間の割合 / 返事が来るまでの時間 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>冗長化 | 部品を複数用意して、1つが止まっても動くようにすること | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>リストア（Restore） | バックアップからデータを戻すこと | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| <span class="term-star">★</span>SLO | チームで決めた、サービスの品質の目標値 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| ☆SLI / SLA | 品質を測る指標 / 利用者との約束 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| ☆トレース / Observability | リクエストの通り道の記録 / 外から内部の状態を理解できる度合い | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| ☆SRE | ソフトウェアの技術で運用の問題を解決する考え方・職種 | [運用と監視](../beginner/12-ops/01-monitoring.md) |
| ☆ヘルスチェック | サーバーが正しく動ける状態かを確かめる仕組み | [障害を調べよう](../beginner/12-ops/02-incident.md) |
| ☆スループット | 一定時間に処理できるリクエストの数 | [障害を調べよう](../beginner/12-ops/02-incident.md) |

## 13 データエンジニアリング

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>CSV | 値をカンマで区切った、表のデータのファイル形式 | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>ETL | 取り出す・整える・書き込む、というデータ処理の流れ | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>データパイプライン | データの処理を順番に自動で進める仕組み | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>バッチ処理 | ためたデータを、まとめて処理すること | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>データレイク | いろいろなデータを元の形のまま大量に置く場所 | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>データウェアハウス（DWH） | 整えたデータを、分析しやすく置く場所 | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>スキーマ（Schema） | データの形の決まり | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| <span class="term-star">★</span>データ品質 | データが正しく、そろっていて、使える状態かどうか | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| ☆ELT / ストリーム処理 | 書き込んでから整える方法 / 届くたびにすぐ処理すること | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |
| ☆データマート | 目的別に切り出した、小さなDWH | [データ活用の全体像](../beginner/13-data/01-pipeline.md) |

## 14 AI・機械学習

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>AI（人工知能） | 人のように賢くふるまうコンピュータの技術全体 | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>機械学習 | データから規則を学ばせる方法 | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>深層学習 | 多くの層のニューラルネットワークで学ぶ機械学習 | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>教師あり学習 | 正解付きのデータから学ぶ方法 | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>データセット / モデル | 学習に使うデータの集まり / 答えを出す仕組み | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>学習 / 推論 / 評価 | モデルを作る / 答えを出す / 正しさを測る | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| ☆教師なし学習 / 強化学習 | 正解なしで学ぶ / 試してごほうびで学ぶ | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| ☆特徴量 | 答えを出す手がかりになる数値 | [データから学ぶ仕組みを作ろう](../beginner/14-aiml/01-ml.md) |
| <span class="term-star">★</span>生成AI | 文章や画像などを新しく作るAI | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>LLM | ぼう大な文章から学習した、文章を作るモデル | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>トークン（Token） | LLMが文章を扱う単位 | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>プロンプト（Prompt） | LLMへの指示や質問 | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>コンテキスト（Context） | LLMが次を予測するときに考えに入れる情報 | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>ハルシネーション | 事実と違うことを、それらしく答えること | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| ☆ファインチューニング | 学習済みのモデルを、追加のデータでさらに学習させること | [LLMの仕組みを体験しよう](../beginner/14-aiml/03-llm.md) |
| <span class="term-star">★</span>RAG | 資料を検索してプロンプトに加え、答えさせる方法 | [RAGとAIエージェント](../beginner/14-aiml/04-rag.md) |
| <span class="term-star">★</span>AIエージェント | 道具を使いながら、自分で作業を進めるAI | [RAGとAIエージェント](../beginner/14-aiml/04-rag.md) |
| ☆Embedding / ベクトル | 文章などを、意味を表す数字の並びにしたもの | [RAGとAIエージェント](../beginner/14-aiml/04-rag.md) |
| ☆MCP | AIエージェントと外部の道具・データをつなぐ共通の決まり | [RAGとAIエージェント](../beginner/14-aiml/04-rag.md) |

## 15 AI開発ツール — Claude Code

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| <span class="term-star">★</span>Claude Code | ファイルの読み書きやコマンドの実行をしながら作業する、AIエージェント | [Claude Codeの仕組みと安全な使い方](../beginner/15-aidev/01-basics.md) |
| <span class="term-star">★</span>権限（パーミッション） | Claudeが道具を使ってよいかどうかの決まり。書き換えや実行の前に確認する | [Claude Codeの仕組みと安全な使い方](../beginner/15-aidev/01-basics.md) |
| <span class="term-star">★</span>Plan mode | 書き換える前に、調べて計画を提案するモード | [Claude Codeの仕組みと安全な使い方](../beginner/15-aidev/01-basics.md) |
| <span class="term-star">★</span>CLAUDE.md | Claudeが毎回最初に読む、プロジェクトの説明やルールのファイル | [CLAUDE.mdとsettings.json](../beginner/15-aidev/02-config.md) |
| <span class="term-star">★</span>settings.json | Claude Codeの動き方や権限の設定ファイル | [CLAUDE.mdとsettings.json](../beginner/15-aidev/02-config.md) |
| <span class="term-star">★</span>設定スコープ | 設定がどの範囲に効くか（ユーザー・プロジェクト共有・プロジェクトローカル） | [CLAUDE.mdとsettings.json](../beginner/15-aidev/02-config.md) |
| ☆Rules（`.claude/rules/`） | ファイルの種類や場所ごとのルール。関係するファイルを触るときだけ読まれる | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| ☆Hooks | 決まったタイミング（ファイルの編集の後など）で、**必ず**コマンドを実行する仕組み。指示ではなく、Claude Codeそのものが実行する | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| ☆Subagents | 別の会話で、特定の作業を任せる助手。結果の要約だけが戻ってくる | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| ☆Plugins | Skill・Hooks・設定などをまとめて配布する仕組み | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| <span class="term-star">★</span>Skill | くり返し使う作業の手順や知識をまとめたもの。`/名前`で呼べる | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| <span class="term-star">★</span>Output style | 応答の口調・長さ・形を、会話全体で切り替える機能 | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |
| ☆Rules / Hooks / Subagents / Plugins | 上の表を参照 | [SkillとOutput style](../beginner/15-aidev/03-skill-style.md) |

## 16 IT周辺領域・職種マップ

| 用語 | 意味 | 学ぶページ |
|---|---|---|
| ☆組み込み | 家電・車・機械の中に入って、その機械を動かすソフトウェア。決まった仕事を、小さなコンピュータで確実に行う | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆IoT | 機器やセンサーをインターネットにつなぎ、データを集めたり、遠くから操作したりする仕組み | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆エッジコンピューティング | データが生まれる場所の近くで処理する考え方。全部をクラウドに送らず、近くで素早く判断する | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆モバイルアプリ | スマホで動くアプリ。画面はスマホで動き、データはAPI（06章）でサーバーとやり取りすることが多い | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆分散システム | 複数のコンピュータが、ネットワークでつながって協力して動く仕組み | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆メッセージキュー | 送る側と受け取る側の間で、仕事（メッセージ）を順番に預かる仕組み | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆キャッシュ | よく使うデータを、速く取り出せる場所に一時的に置いておくこと | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆CDN | 画像や画面のファイルを、世界中の利用者の近くのサーバーにコピーして配る仕組み | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |
| ☆ブロックチェーン | 取引の記録を、たくさんのコンピュータで同じように持ち合い、あとから書き換えにくくする仕組み。暗号資産のほか、記録の改ざんを防ぎたい場面で使われる。ただし、普通のデータベースで十分な場面も多い | [IT周辺領域を見渡そう](../beginner/16-map/01-landscape.md) |

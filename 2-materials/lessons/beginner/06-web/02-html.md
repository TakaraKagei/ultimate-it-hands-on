---
id: B01-WEB-002
title: HTML・CSS・JavaScript
level: 初級
area: Web・アプリケーション
required: true
time_min: 45
cost: 無料
env: [macOS, Linux, WSL2, ブラウザ]
checked: 2026-12-21
sources:
  - title: "MDN：ウェブ入門"
    url: "https://developer.mozilla.org/ja/docs/Learn_web_development/Getting_started/Your_first_website"
  - title: "MDN：HTML によるコンテンツの構造化"
    url: "https://developer.mozilla.org/ja/docs/Learn_web_development/Core/Structuring_content"
---

# HTML・CSS・JavaScript

## このページでできるようになること

- HTML・CSS・JavaScriptの役割の違いを説明できる
- HTMLで要素を作り、CSSで見た目を変えられる
- JavaScriptで、ボタンを押したときの動きを付けられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `06-web/02-html/index.html` | 自分で作る（`B01-WEB-002-H1`） |
| `06-web/02-html/script.js` | 自分で作る（`B01-WEB-002-H1`） |
| `06-web/02-html/style.css` | 自分で作る（`B01-WEB-002-H1`） |

!!! mydiagram "今回の構成図"

    06章の最初に描いた自分の構成図（`06-web/01-web/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図の「静的なファイル」（HTML・CSS・JavaScript）です
    - 届いたファイルがどこで動くか（サーバーか、ブラウザか）を、図に書きこもう

## まずイメージをつかもう

Webページは、家づくりに似ています。

| 家 | Webページ | 役割 |
|---|---|---|
| 柱や部屋の間取り | **HTML** | 中身と構造（見出し、段落、ボタン） |
| 壁紙や家具の色 | **CSS** | 見た目（色、大きさ、配置） |
| 電気やスイッチ | **JavaScript** | 動き（ボタンを押したら何かが起きる） |

```mermaid
flowchart LR
  H["HTML<br>構造"] --> P["ブラウザが<br>組み合わせて表示"]
  C["CSS<br>見た目"] --> P
  J["JavaScript<br>動き"] --> P
```

## 仕組みを知ろう

### HTML

HTMLは、**タグ**で中身を囲んで、それが何かを表します。

```html title="一般形"
<タグ名>中身</タグ名>               <!-- 中身をタグで囲む -->
<タグ名 属性名="値">中身</タグ名>   <!-- 属性で、情報を足す（例：id="名前"） -->
<タグ名 属性名="値">                <!-- 中身のないタグ（meta・link など）は、閉じるタグを書かない -->
```

たとえば、次のようになります。

```html
<h1>見出し</h1>
<p id="message">段落です。</p>
<button id="ok">ボタン</button>
```

`id`は、要素に付ける名前です。CSSやJavaScriptから、この名前で要素を指定します。

### CSS

CSSでは、「どの要素の」「何を」「どうするか」を書きます。

```css title="一般形"
セレクター {          /* どの要素に。h1 ならタグの名前、#名前 なら id が「名前」の要素 */
  プロパティ: 値;     /* 何を、どうするか（例：color: red; は、文字の色を赤に） */
}
```

`/*`と`*/`の間は、コメントです。たとえば、次のようになります。

```css
#message {
  color: red;
  font-size: 2rem;
}
```

`#message`は「idが`message`の要素」という意味です。`{ }`の中に、見た目のルールを書きます。

### JavaScript

```javascript title="一般形"
const 名前 = 値;                          // 変数を作る（あとで値を変える変数は let 名前 = 値;）
document.getElementById("id の名前")      // HTMLの中から、その id の要素を探す
要素.addEventListener("click", () => {    // 要素がクリックされたら、{ } の中を実行する
  処理;
});
要素.textContent = 文字;                  // 要素の中の文字を変える
変数 = 変数 + 1;                          // 変数を1増やす（let で作った変数だけ）
数 + " 文字"                              // 数と文字を + でつなぐと、文字になる（例：3 + " 回" は "3 回"）
```

`//`から後ろは、コメントです。文の終わりには`;`を付けます。たとえば、次のようになります。

```javascript
const button = document.getElementById("ok");
button.addEventListener("click", () => {
  document.getElementById("message").textContent = "押されました";
});
```

「idが`ok`の要素がクリックされたら、`message`の文字を変える」という意味です。JavaScriptはブラウザの中で動きます。

### 覚えておく言葉

| 用語 | 意味 |
|---|---|
| <span class="term-star">★</span>HTML | Webページの中身と構造を表す言語 |
| <span class="term-star">★</span>CSS | Webページの見た目を決める言語 |
| <span class="term-star">★</span>JavaScript | ブラウザの中で動き、ページに動きを付ける言語 |
| ☆SPA | ページを切り替えずに、JavaScriptで画面を書き換えるWebアプリ |

## コードを読もう

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `06-web/02-html/index.html`
- `06-web/02-html/script.js`
- `06-web/02-html/style.css`

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 06-web/02-html
touch 06-web/02-html/index.html 06-web/02-html/script.js 06-web/02-html/style.css
```

HTMLのファイル全体は、次の形です。`<head>`の中に、CSSを読み込む`<link>`を、`<body>`の最後に、JavaScriptを読み込む`<script>`を書きます。

```html title="一般形"
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">                          <!-- 文字コード -->
  <meta name="viewport" content="width=device-width, initial-scale=1">   <!-- スマートフォンでも、ちょうどよい幅で表示する -->
  <title>タブに出る題名</title>
  <link rel="stylesheet" href="CSSのファイル">    <!-- CSS を読み込む -->
</head>
<body>
  画面に出す中身
  <script src="JavaScriptのファイル"></script>    <!-- JavaScript を読み込む -->
</body>
</html>
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。

```html title="06-web/02-html/index.html"
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>はじめてのWebページ</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <h1>はじめてのWebページ</h1>
  <p>ボタンを押した回数を数えます。</p>

  <!-- TODO 1: id が "count" の段落（p）を作り、中身を「0 回」にしよう -->

  <button id="count-button">押してね</button>

  <script src="script.js"></script>
</body>
</html>
```

```javascript title="06-web/02-html/script.js"
// ボタンを押した回数を数えるプログラム
let count = 0;

const button = document.getElementById("count-button");
const countText = document.getElementById("count");

button.addEventListener("click", () => {
  // TODO 3: count を1増やし、countText の表示を「〇 回」に変えよう
  // ヒント：countText.textContent = count + " 回";
});
```

```css title="06-web/02-html/style.css"
body {
  font-family: sans-serif;
  max-width: 600px;
  margin: 40px auto;
  padding: 0 16px;
}

h1 {
  color: #2e7d32;
}

button {
  font-size: 1.2rem;
  padding: 8px 24px;
  cursor: pointer;
}

/* TODO 2: id が "count" の要素の文字を大きく（font-size: 2rem）しよう */
```

打ち込んだ`script.js`を読み返して、次の問題を考えます。TODOはまだ書かなくてかまいません。

!!! question "読んで説明しよう　`B01-WEB-002-Q1`"

    - `document.getElementById("count")`は、HTMLの中のどの要素を探しているでしょうか。
    - 今の`index.html`には、その要素がありません。このままボタンを押すと、どうなると思いますか。

## 自分で書いてみよう　`B01-WEB-002-H1`

`06-web/02-html/`の3つのファイルのTODOを書きます。

3つのファイルは、次のようにつながっています。

```mermaid
flowchart LR
  H["index.html<br>段落 id=count<br>ボタン id=count-button"] -->|"link で読み込む"| C["style.css<br>#count の見た目"]
  H -->|"script で読み込む"| J["script.js"]
  J -->|"getElementById で<br>要素を探す"| H
```

ボタンを押すと、次の順番で表示が変わります。

```mermaid
sequenceDiagram
  participant U as あなた
  participant B as ボタン
  participant J as script.js
  participant P as 段落 #count
  U->>B: クリックする
  B->>J: click のイベントを知らせる
  J->>J: count を1増やす
  J->>P: textContent を「1 回」に変える
```

| ファイル | TODO |
|---|---|
| `index.html` | TODO 1：`id`が`count`の段落（`<p>`）を作り、中身を「0 回」にする |
| `style.css` | TODO 2：`#count`の文字を大きく（`font-size: 2rem`）する |
| `script.js` | TODO 3：`count`を1増やし、表示を「〇 回」に変える |

書けたら、ページを表示します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python -m http.server 8002 --directory 06-web/02-html
```

`--directory フォルダ`は、そのフォルダの中のファイルを返す指定です。`8002`は、待ち受けるポートの番号です。

`python -m http.server`は、フォルダの中のファイルをそのまま返す、静的なWebサーバーです。ブラウザで <http://localhost:8002> を開きます。

**確認：** ボタンを押すたびに「1 回」「2 回」…と大きな文字で増えていけば成功です。終わったら、ターミナルで`Ctrl`＋`C`を押してサーバーを止めます。

!!! info "うまく動かないとき"

    開発者ツール（前のレッスン）の「Console」タブを開くと、JavaScriptのエラーが表示されます。エラーの読み方は、Pythonと同じく「何が・どこで」を探します。

!!! question "考えてみよう　`B01-WEB-002-Q2`"

    ページを再読み込みすると、回数は0に戻ります。なぜでしょうか。

    再読み込みしても回数を覚えておくには、どこにデータを保存すればよさそうでしょうか。

## Claudeと答え合わせしよう

```text
B01-WEB-002-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - HTMLは構造、CSSは見た目、JavaScriptは動き
    - `id`を付けると、CSSやJavaScriptからその要素を指定できる
    - JavaScriptはブラウザの中で動く。エラーは開発者ツールの「Console」で見る

## よくあるつまずき

| 状況 | 確認すること |
|---|---|
| ボタンを押しても何も起きない | Consoleにエラーがないか。`id`のつづりがHTMLとJavaScriptで同じか |
| CSSが効かない | `#count`の`#`を付けたか。ファイルを保存して再読み込みしたか |
| `Address already in use` | 8002番ポート（03章で学んだ「部屋番号」）を、ほかのターミナルで動かしたままのサーバーが使っていないか。そのサーバーを`Ctrl`＋`C`で止めるか、`8003`など別の番号にする |

!!! next "次のレベル"

    中級では、JavaScriptからAPIを呼び出して画面を書き換える方法や、フレームワーク（React など）を学びます。

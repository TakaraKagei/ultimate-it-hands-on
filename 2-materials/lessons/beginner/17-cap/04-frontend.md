---
id: B01-CAP-004
title: 画面を作ろう
level: 初級
area: 総合プロジェクト
required: true
time_min: 35
cost: 無料
env: [macOS, Linux, WSL2]
checked: 2026-12-21
sources:
  - title: "MDN：フェッチ API の使用"
    url: "https://developer.mozilla.org/ja/docs/Web/API/Fetch_API/Using_Fetch"
---

# 画面を作ろう

## このページでできるようになること

- JavaScriptの`fetch`で、APIからデータを取り出して画面に表示できる
- フォームの入力を、JSONにしてAPIに送れる
- アプリ全体（画面・API・データベース）を動かして確かめられる

## このレッスンで使うファイル

作業フォルダ（`1-workspace`）をVS Codeで開いておきましょう。パスは、作業フォルダから見た場所です。

| ファイル・フォルダ | 使い方 |
|---|---|
| `17-cap/app/static/index.html` | 自分で作る（`B01-CAP-004-H1`） |
| `17-cap/app/static/style.css` | 自分で作る（`B01-CAP-004-H1`） |
| `17-cap/app/static/app.js` | 自分で作る（`B01-CAP-004-H1`） |
| `17-cap/app/notes_db.py`・`server.py` | CAP-002・003で作ったファイル |

!!! mydiagram "今回の構成図"

    17章の最初に描いた自分の構成図（`17-cap/01-design/architecture.drawio`）を開いて、横に置こう。

    - 今回作るのは、図の画面のファイル（index.html・style.css・app.js）です
    - 画面のファイルが、どこから届いて、どこで動くかを、図で確かめよう

## まずイメージをつかもう

```mermaid
sequenceDiagram
  participant U as あなた
  participant B as ブラウザ（app.js）
  participant S as server.py
  B->>S: ページを開いたら GET /api/notes
  S-->>B: 一覧と合計
  B->>B: 画面に表示
  U->>B: フォームに入力して「記録する」
  B->>S: POST /api/notes（JSON）
  S-->>B: 201 または 400
  B->>S: もう一度 GET /api/notes
  B->>B: 表示を更新
```

## 仕組みを知ろう

| 書き方 | 意味 |
|---|---|
| `await fetch("/api/notes")` | GETでAPIを呼び、返事（response）を待つ |
| `await response.json()` | 返事の本文をJSONとして読み、JavaScriptのデータにする |
| `fetch(url, { method: "POST", headers: {...}, body: ... })` | POSTで送る |
| `JSON.stringify(note)` | JavaScriptのデータを、JSONの文字列にする |
| `response.ok` | ステータスコードが200番台なら`true` |

`async`と`await`は、「返事が来るまで待ってから、次に進む」という書き方です。

```javascript title="一般形"
async function 関数名() {                       // 中で await を使う関数には、async を付ける
  const response = await fetch("パス");         // GET で呼び、返事を待つ
  const data = await response.json();           // 返事の本文（JSON）を読んで、データにする
}

const response = await fetch("パス", {          // POST で送る
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(送るデータ),             // データを、JSON の文字にして送る
});
```

!!! warning "表示には textContent を使う"

    メモの文字を`innerHTML`で画面に入れると、メモに`<script>`などのタグが書かれていたとき、それが動いてしまいます（XSS、11章）。`app.js`では`textContent`を使っています。

### 画面を書きかえる書き方

`app.js`では、ほかにも次の書き方を使います。06章02で使った`getElementById`や`addEventListener`の仲間です。

| 書き方 | 意味 |
|---|---|
| `document.querySelector("#title")` | `id="title"`の要素を探す（`#`は「idが」という印） |
| `const 名前 = 値` | 名前を付けて値を入れる（あとで入れかえない名前） |
| `for (const note of data.notes) { … }` | リストの要素を1つずつ取り出してくり返す（Pythonの`for note in …:`） |
| `` `${式}分` `` | テンプレート文字列。`${ }`の中に式の値が入る（Pythonの`f"…"`と同じ） |
| `Number("30")` | 文字を数にする（Pythonの`int`） |
| `document.createElement("li")` | 新しい`<li>`の要素を作る |
| `リスト.appendChild(要素)` | 要素を、リストの最後に付け足して、画面に出す |
| `要素.innerHTML = ""` | 要素の中身を空にする |
| `event.preventDefault()` | フォームを送ったときの、ページの読み込み直しを止める |
| `form.reset()` | フォームの入力を空に戻す |

形にまとめると、次のようになります。

```javascript title="一般形"
const 名前 = document.querySelector("#id の名前");   // その id の要素を探す
for (const 変数 of リスト) {                        // リストの要素を1つずつ取り出して、くり返す
  処理;
}
`文字${式}文字`                                     // テンプレート文字列（` で囲む）
if (条件) {                                         // 条件が正しければ
  処理;
} else {                                            // そうでなければ
  処理;
}
要素.addEventListener("submit", async (event) => {  // フォームが送られたら、{ } の中を実行する
  event.preventDefault();
});
```

HTMLのフォームは、次の形です。

```html title="一般形"
<form id="名前">
  <label>説明の文字
    <input id="名前" type="入力の種類" required>   <!-- 入力欄。type="text" は文字、type="number" は数。required は「必ず入力する」 -->
  </label>
  <button type="submit">ボタンの文字</button>       <!-- 押すと、フォームが送られる -->
</form>
```

### ブラウザのコンソールで小さく試そう

**これから何をするか：** このあと`app.js`に、学習メモアプリの画面の動きを書きます。`app.js`は、次の2つのことをします。

- `loadNotes()`：APIからメモの一覧を取り出し（TODO 8）、画面のリストを空にしてから、メモを1件ずつ`li`にして付け足す
- フォームが送られたとき：入力欄の値を集めて、APIに`POST`で送り（TODO 9）、うまくいけば一覧を読み直し、だめならエラーの文を表示する

自分で書くのはTODO 8と9の`fetch`ですが、ほかの行も、意味が分かってから打ち込めるように、使う書き方を順に試します。

| 順 | 試すこと | `app.js`のどこで使うか |
|---|---|---|
| 1 | リストのくり返しと、テンプレート文字列 | `loadNotes`で、メモを1件ずつ取り出し、`日付　題名（30分）`の文字にする |
| 2 | 文字と数の違い | フォームの`minutes`を、`Number`で数にする |
| 3 | 要素を作って、付け足す・空にする | `loadNotes`で、リストを空にしてから`li`を付け足す |
| 4 | `fetch`でAPIを呼ぶ（GET） | TODO 8：一覧を取り出す |
| 5 | `fetch`でAPIに送る（POST）・失敗を見分ける | TODO 9：メモを送る。`response.ok`で、成功か失敗かを分ける |

Pythonの対話モードと同じように、ブラウザの開発者ツールの「Console」（コンソール）で、JavaScriptを1行ずつ試せます。教材サイトのページで`F12`キー（Macは`Cmd`＋`Option`＋`I`）を押して開発者ツールを開き、「Console」タブを選びます。`>`の後ろに打って、`Enter`を押します。

#### 1. リストのくり返しと、テンプレート文字列

**目的：** `loadNotes`は、APIから受け取ったメモ（`data.notes`）を1件ずつ取り出し、`` `${note.title}（${note.minutes}分）` ``のような文字にして表示します。その2つの書き方を試します（上の「仕組みを知ろう」で見ました）。

```js
> const notes = [{ title: "SQLのJOIN", minutes: 30 }, { title: "HTTP", minutes: 20 }]
undefined
> for (const note of notes) { console.log(note.title) }
SQLのJOIN
HTTP
undefined
> `${notes[0].title}（${notes[0].minutes}分）`
'SQLのJOIN（30分）'
```

| 行 | すること |
|---|---|
| `const notes = [...]` | メモ2件のリストを作る。1件は`{ title: …, minutes: … }`のオブジェクト（Pythonの辞書にあたる） |
| `for (const note of notes) { console.log(note.title) }` | 1件ずつ`note`に取り出し、題名を表示する。`console.log(値)`は、コンソールに値を表示する（Pythonの`print`） |
| `` `${notes[0].title}（${notes[0].minutes}分）` `` | `` ` ``で囲んだ文字の中の`${…}`に、値を入れる（Pythonの`f"…"`と同じ） |

`undefined`は「この行には、返す値がない」という表示です。気にしなくてかまいません。

#### 2. 文字と数の違い

**目的：** フォームの入力欄の値（`.value`）は、数を打っても文字として取り出されます。`server.py`は`minutes`を数として受け取るので、`app.js`では`Number(…)`で数にしてから送ります。文字のままだと何が起きるかを確かめます。

```js
> Number("30") + 1
31
> "30" + 1
'301'
```

`Number("30") + 1`は数の足し算で`31`、`"30" + 1`は文字をつなげて`'301'`になりました。

#### 3. 要素を作って、付け足す・空にする

**目的：** `loadNotes`は、まず画面のリストを空にし（`list.innerHTML = ""`）、メモを1件ずつ`li`の要素にして付け足します。空にしないと、読み直すたびに同じメモが増えてしまいます。ここでは画面に出さず、`outerHTML`（要素をHTMLの文字にしたもの）で中身を確かめます。

```js
> const list = document.createElement("ul")
undefined
> const item = document.createElement("li")
undefined
> item.textContent = "SQLのJOIN（30分）"
'SQLのJOIN（30分）'
> list.appendChild(item)
<li>SQLのJOIN（30分）</li>
> list.outerHTML
'<ul><li>SQLのJOIN（30分）</li></ul>'
> list.innerHTML = ""
''
> list.outerHTML
'<ul></ul>'
```

| 行 | すること |
|---|---|
| `document.createElement("ul")`・`("li")` | `ul`（リスト）と`li`（リストの1項目）の要素を作る |
| `item.textContent = "…"` | `li`の中の文字を入れる |
| `list.appendChild(item)` | `li`を`ul`の中に付け足す |
| `list.innerHTML = ""` | `ul`の中身を空にする |

`app.js`の`loadNotes`は、この「空にして、1件ずつ`li`を作って付け足す」を、メモの数だけくり返しています。表示のされ方は、ブラウザによって少し違うことがあります。

#### 4. `fetch`でAPIを呼ぶ（GET）

**目的：** TODO 8では、`fetch`で`GET /api/notes`を呼び、返ってきたJSONを`data`に入れます。本物のAPIを呼んで、何が返ってくるかを確かめます。前のレッスンで作った`server.py`を起動します。

```bash
cd ~/ultimate-it-hands-on/1-workspace
source ../.venv/bin/activate
python 17-cap/app/server.py
```

ブラウザで <http://127.0.0.1:8005/api/notes> を開くと、メモの一覧のJSONが表示されます。このページで開発者ツールの「Console」を開き、次を打ちます（同じサーバーのページから呼ぶので、パスだけで呼べます）。

```js
> const response = await fetch("/api/notes")
undefined
> response.status
200
> response.ok
true
> await response.json()
{notes: Array(0), total_minutes: 0}
```

| 行 | すること |
|---|---|
| `const response = await fetch("/api/notes")` | `GET /api/notes`を呼ぶ。答えが届くまで`await`で待つ |
| `response.status`・`response.ok` | ステータスコードは200。200番台なら`ok`が`true` |
| `await response.json()` | 本文のJSONを読む。TODO 8では、これを`data`に入れる |

`notes`と`total_minutes`の中身は、前のレッスンで追加したメモによって変わります。

#### 5. `fetch`でAPIに送る（POST）・失敗を見分ける

**目的：** TODO 9では、フォームの中身を`POST /api/notes`で送ります。`app.js`は、そのあと`response.ok`を見て、成功なら一覧を読み直し、失敗ならサーバーが返したエラーの文を表示します。正しいメモと、題名が空のメモを送って、両方の場合を確かめます。

```js
> const sent = await fetch("/api/notes", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "HTTP", minutes: 20 }) })
undefined
> sent.status
201
> await sent.json()
{id: 1}
> const bad = await fetch("/api/notes", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "", minutes: 20 }) })
undefined
> bad.ok
false
> await bad.json()
{error: 'title は1〜100文字で入力してください'}
```

| 部分 | すること |
|---|---|
| `fetch("/api/notes", { method: "POST", … })` | 2つ目に設定を渡すと、`GET`以外のリクエストを送れる |
| `headers: { "Content-Type": "application/json" }` | 本文がJSONだと、サーバーに伝える |
| `body: JSON.stringify({ … })` | 送るオブジェクトを、JSONの文字にする |
| `sent.status`・`await sent.json()` | 201（作った）と、新しいメモの`id`が返る |
| `bad.ok`・`await bad.json()` | 題名が空なのでサーバーが400を返し、`ok`が`false`になる。本文の`error`に理由が入っている。`app.js`は、これを画面に表示する |

`id`の数は、それまでのメモの数によって変わります。試し終わったら、ターミナルで`Ctrl`＋`C`を押してサーバーを止めます。ここで追加した「HTTP」のメモは、残っていてもかまいません。

## コードを読もう

**作るファイル**（作業フォルダ`1-workspace`の中）：

- `17-cap/app/static/app.js`
- `17-cap/app/static/index.html`
- `17-cap/app/static/style.css`

まず、フォルダと空のファイルを作ります。

```bash
cd ~/ultimate-it-hands-on/1-workspace
mkdir -p 17-cap/app/static
touch 17-cap/app/static/app.js 17-cap/app/static/index.html 17-cap/app/static/style.css
```

VS Codeのエクスプローラーで作ったファイルを開き、次のコードを自分で打ち込みます。コピーして貼り付けずに、1行ずつ意味を考えながら打ちましょう。`...`の部分は、説明を読んで自分で考えて書きます。

```javascript title="17-cap/app/static/app.js"
// 学習メモアプリの画面の動き。API（server.py）とやり取りする。

const form = document.querySelector("#note-form");
const message = document.querySelector("#message");
const list = document.querySelector("#notes");
const total = document.querySelector("#total");

// メモの一覧を取り出して、画面に表示する
async function loadNotes() {
  // TODO 8: fetch で GET /api/notes を呼び、結果のJSONを data に入れよう
  const data = ...;

  total.textContent = data.total_minutes;
  list.innerHTML = "";
  for (const note of data.notes) {
    const item = document.createElement("li");
    // textContent を使う（innerHTML に入れると、メモに書かれたタグが動いてしまう）
    item.textContent = `${note.created_at}　${note.title}（${note.minutes}分）`;
    list.appendChild(item);
  }
}

// フォームが送られたら、APIにメモを送る
form.addEventListener("submit", async (event) => {
  event.preventDefault(); // ページの再読み込みを止める
  const note = {
    title: document.querySelector("#title").value,
    minutes: Number(document.querySelector("#minutes").value),
  };

  // TODO 9: fetch で POST /api/notes を呼ぼう。
  //         method は "POST"、headers に Content-Type: application/json、
  //         body は JSON.stringify(note)
  const response = ...;

  if (response.ok) {
    message.textContent = "";
    form.reset();
    await loadNotes();
  } else {
    const data = await response.json();
    message.textContent = data.error;
  }
});

loadNotes();
```

```html title="17-cap/app/static/index.html"
<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>学習メモ</title>
  <link rel="stylesheet" href="/style.css">
</head>
<body>
  <main>
    <h1>学習メモ</h1>

    <form id="note-form">
      <label>学んだこと
        <input id="title" type="text" maxlength="100" required>
      </label>
      <label>時間（分）
        <input id="minutes" type="number" min="1" max="1440" required>
      </label>
      <button type="submit">記録する</button>
    </form>
    <p id="message" role="status"></p>

    <p>合計：<strong id="total">0</strong> 分</p>
    <ul id="notes"></ul>
  </main>
  <script src="/app.js"></script>
</body>
</html>
```

```css title="17-cap/app/static/style.css"
body {
  font-family: system-ui, sans-serif;
  background: #f6f7f9;
  color: #222;
}

main {
  max-width: 560px;
  margin: 2rem auto;
  padding: 1.5rem;
  background: #fff;
  border-radius: 8px;
}

form {
  display: grid;
  gap: 0.75rem;
}

label {
  display: grid;
  gap: 0.25rem;
}

input,
button {
  font-size: 1rem;
  padding: 0.5rem;
}

#message {
  color: #b00020;
}

li {
  padding: 0.5rem 0;
  border-bottom: 1px solid #eee;
}
```

`17-cap/app/static/app.js`の、`loadNotes`の後半（`for`の部分）と、フォームの`submit`の後半（`response.ok`の部分）を読みます。

!!! question "読んで説明しよう　`B01-CAP-004-Q1`"

    1. `event.preventDefault()`がないと、「記録する」を押したときに何が起きるでしょうか（ヒント：フォームの送信の、もともとの動き）。
    2. 記録に成功したとき、`loadNotes()`をもう一度呼んでいるのはなぜでしょうか。

## 自分で書いてみよう　`B01-CAP-004-H1`

骨組みの2つの`...`の部分を、自分で書きます。

- TODO 8：`fetch`で一覧を取り出し、`response.json()`で`data`にする
- TODO 9：`fetch`で`POST`する

```bash
python check.py B01-CAP-004-H1
```

```text
✅ 1 画面のファイルが配られる
✅ 2 一覧を取り出す
✅ 3 メモを送る

合格：3/3。Claudeと答え合わせをしてみよう。
```

## 動かしてみよう

`check.py`は、書き方を確かめるだけです。動きは、ブラウザで自分の目で確かめます。

```bash
python 17-cap/app/server.py
```

ブラウザで <http://127.0.0.1:8005> を開き、次のことを確かめます。

1. メモを記録すると、一覧のいちばん上に出て、合計が増える
2. 学んだことを空白だけにして記録すると、赤い文字でエラーが出る
3. ページを再読み込みしても、記録したメモが残っている（データベースに保存されている）

うまく動かないときは、ブラウザの開発者ツール（06章）の「コンソール」と「ネットワーク」を見ます。

確かめたら、サーバーを`Ctrl + C`で止めて、コミットします。

```bash
git add 17-cap/app/static/
git commit -m "Add notes page and connect it to API"
```

!!! question "考えてみよう　`B01-CAP-004-Q2`"

    ブラウザで確かめた3つのうち、3番目（再読み込みしても残っている）は、アプリのどの層のおかげでしょうか。もし`server.py`がデータベースを使わず、Pythonのリストにメモを入れていたら、どうなるでしょうか。

## Claudeと答え合わせしよう

```text
B01-CAP-004-Q2
私の考え：
（ここに書く）
```

!!! essential "ここが大事"

    - 画面は`fetch`でAPIを呼び、JSONでやり取りする
    - 利用者が入力した文字は`textContent`で表示する
    - 自動のチェックに加えて、実際にブラウザで動かして確かめる

## よくあるつまずき

| 症状 | 原因と対処 |
|---|---|
| 一覧が表示されない | 開発者ツールのコンソールのエラーを読みます。`fetch`のパスや、`await`の書き忘れを確認します |
| 記録しても何も起きない | ネットワークのタブで、POSTのステータスコードを見ます。400なら、返ってきたエラーの文を読みます |
| ページが真っ白 | サーバーが起動しているか、URLのポート番号（8005）を確認します |

!!! next "次のレベル"

    中級では、ReactなどのUIライブラリや、TypeScriptを使った画面づくりを学びます。

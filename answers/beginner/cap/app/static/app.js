// 学習メモアプリの画面の動き。API（server.py）とやり取りする。

const form = document.querySelector("#note-form");
const message = document.querySelector("#message");
const list = document.querySelector("#notes");
const total = document.querySelector("#total");

// メモの一覧を取り出して、画面に表示する
async function loadNotes() {
  // TODO 8: fetch で GET /api/notes を呼び、結果のJSONを data に入れよう
  const response = await fetch("/api/notes");
  const data = await response.json();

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
  const response = await fetch("/api/notes", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(note),
  });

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

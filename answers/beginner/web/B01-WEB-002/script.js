// ボタンを押した回数を数えるプログラム
let count = 0;

const button = document.getElementById("count-button");
const countText = document.getElementById("count");

button.addEventListener("click", () => {
  // TODO 3: count を1増やし、countText の表示を「〇 回」に変えよう
  count = count + 1;
  countText.textContent = count + " 回";
});

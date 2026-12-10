// 数あて ゲーム（09_完成見本_数あてゲーム.html から 読みこまれる）

// 使う 要素を 先に 見つけて、変数に 入れて おく
const yosouInput = document.getElementById("yosou");
const kotaeBtn   = document.getElementById("kotae");
const hint       = document.getElementById("hint");
const kaisuSpan  = document.getElementById("kaisu");
const rireki     = document.getElementById("rireki");
const againBtn   = document.getElementById("mouichido");

let seikai;   // 正解の 数
let kaisu;    // こたえた 回数

// ゲームを 始める（最初と「もう一度」の とき）
function start() {
  seikai = Math.floor(Math.random() * 100) + 1;   // 1〜100
  kaisu = 0;
  kaisuSpan.textContent = kaisu;
  rireki.innerHTML = "";
  hint.textContent = "数を 入れて「こたえる」を 押してね";
  hint.className = "hint";
  yosouInput.value = "";
  yosouInput.disabled = false;
  kotaeBtn.disabled = false;
  againBtn.classList.add("hidden");
  yosouInput.focus();
}

// こたえる
function kotaeru() {
  const n = Number(yosouInput.value);

  if (yosouInput.value === "" || n < 1 || n > 100) {
    hint.textContent = "1〜100 の 数を 入れてね";
    hint.className = "hint";
    return;   // ここで 終わり（下は しない）
  }

  kaisu++;
  kaisuSpan.textContent = kaisu;

  const li = document.createElement("li");
  li.textContent = n;
  rireki.append(li);

  if (n === seikai) {
    hint.textContent = "正解！ " + kaisu + " 回で 当たり！";
    hint.className = "hint seikai";
    yosouInput.disabled = true;
    kotaeBtn.disabled = true;
    againBtn.classList.remove("hidden");
  } else if (n < seikai) {
    hint.textContent = n + " より 大きい ↑";
    hint.className = "hint ue";
  } else {
    hint.textContent = n + " より 小さい ↓";
    hint.className = "hint shita";
  }

  yosouInput.value = "";
  yosouInput.focus();
}

kotaeBtn.addEventListener("click", kotaeru);
againBtn.addEventListener("click", start);

start();   // ページを 開いたら ゲーム開始

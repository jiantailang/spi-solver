/**
 * sidepanel.js
 * ボタン操作・API通信・結果表示
 */

const API_URL = "http://127.0.0.1:8000/solve";

const solveBtn    = document.getElementById("solve-btn");
const questionEl  = document.getElementById("question");
const answerEl    = document.getElementById("answer");
const statusEl    = document.getElementById("status");
const typeBadge   = document.getElementById("type-badge");
const confidenceEl= document.getElementById("confidence");
const choicesList = document.getElementById("choices-list");

// ---- 手動ボタン ----
solveBtn.addEventListener("click", async () => {
  solveBtn.disabled = true;
  statusEl.textContent = "問題を取得中...";

  const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
  chrome.tabs.sendMessage(tab.id, { type: "EXTRACT" }, async (data) => {
    if (!data || !data.question) {
      showError("問題が見つかりませんでした");
      solveBtn.disabled = false;
      return;
    }
    await callSolver(data);
    solveBtn.disabled = false;
  });
});

// ---- ページ変化の自動検出 ----
chrome.runtime.onMessage.addListener((msg) => {
  if (msg.type === "AUTO_SOLVE" && msg.data?.question) {
    callSolver(msg.data);
  }
});

// ---- API呼び出し ----
async function callSolver(data) {
  questionEl.textContent = data.question;
  answerEl.textContent = "計算中...";
  statusEl.textContent = "";
  choicesList.innerHTML = "";
  typeBadge.style.display = "none";

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        question: data.question,
        choices: data.choices || [],
      }),
    });

    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const json = await res.json();

    showAnswer(json, data.choices || []);
  } catch (e) {
    showError("サーバーに接続できません。uvicorn を起動してください。");
    answerEl.textContent = "-";
  }
}

// ---- 結果表示 ----
function showAnswer(json, choices) {
  answerEl.textContent = json.answer ?? "解答不能";

  typeBadge.textContent = typeLabel(json.question_type);
  typeBadge.style.display = "inline-block";

  if (json.confidence === "high") {
    confidenceEl.className = "confidence-high";
    confidenceEl.textContent = "✓ 高信頼度";
  } else {
    confidenceEl.className = "confidence-low";
    confidenceEl.textContent = "△ 要確認（AI推定）";
  }

  // 選択肢をハイライト表示
  if (choices.length > 0) {
    choicesList.innerHTML = choices.map((c, i) => {
      const isAnswer = c === json.answer;
      return `<li class="${isAnswer ? "highlight" : ""}">${i + 1}. ${c}</li>`;
    }).join("");
  }

  statusEl.textContent = `解答完了 (${json.question_type})`;
}

function showError(msg) {
  statusEl.textContent = msg;
  statusEl.className = "error";
}

function typeLabel(type) {
  const map = {
    speed: "速度・距離", ratio: "割合", work: "仕事算",
    probability: "確率", combination: "場合の数",
    set: "集合", inference: "推論・順序", verbal: "言語",
  };
  return map[type] ?? type;
}

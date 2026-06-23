/**
 * content.js
 * SPIページのDOMから問題・選択肢を抽出し、backgroundに送る
 */

const QUESTION_SELECTORS = [
  ".question-text", ".question_text", "#question",
  "[class*='question']", "p.q-text", ".mondai", ".q_text",
  "td.question", ".exam-question", ".test-question",
];

const CHOICE_SELECTORS = [
  ".choice", ".choices li", "[class*='choice']",
  "input[type='radio'] + label", "label.answer-label",
  ".option", "li.option",
];

function extractQuestion() {
  let questionText = "";
  for (const sel of QUESTION_SELECTORS) {
    const el = document.querySelector(sel);
    if (el && el.innerText.trim().length > 5) {
      questionText = el.innerText.trim();
      break;
    }
  }

  const choiceEls = [];
  for (const sel of CHOICE_SELECTORS) {
    const els = document.querySelectorAll(sel);
    if (els.length > 0) {
      choiceEls.push(...els);
      break;
    }
  }
  const choices = choiceEls.map(el => el.innerText.trim()).filter(t => t.length > 0);

  return { question: questionText, choices };
}

// backgroundからのメッセージを受信
chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg.type === "EXTRACT") {
    sendResponse(extractQuestion());
  }
});

// ページ変化を監視（SPAのページ遷移対応）
let lastQuestion = "";
const observer = new MutationObserver(() => {
  const { question } = extractQuestion();
  if (question && question !== lastQuestion) {
    lastQuestion = question;
    chrome.runtime.sendMessage({ type: "PAGE_CHANGED", data: extractQuestion() });
  }
});
observer.observe(document.body, { childList: true, subtree: true });

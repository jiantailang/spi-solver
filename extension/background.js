/**
 * background.js (Service Worker)
 * ツールバーボタンクリック → サイドパネルを開く
 */

chrome.action.onClicked.addListener((tab) => {
  chrome.sidePanel.open({ tabId: tab.id });
});

// content.js からのページ変化通知をサイドパネルに転送
chrome.runtime.onMessage.addListener((msg) => {
  if (msg.type === "PAGE_CHANGED") {
    chrome.runtime.sendMessage({ type: "AUTO_SOLVE", data: msg.data });
  }
});

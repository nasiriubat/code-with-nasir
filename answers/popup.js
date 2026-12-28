const button = document.querySelector("#count");
const answer = document.querySelector("#answer");

button.addEventListener("click", async () => {
  const [tab] = await chrome.tabs.query({
    active: true,
    currentWindow: true,
  });
  const [page] = await chrome.scripting.executeScript({
    target: { tabId: tab.id },
    func: () => document.body.innerText.split(/\s+/).length,
  });
  const minutes = Math.ceil(page.result / 200);
  answer.textContent = minutes + " min to read (" + page.result + " words)";
});

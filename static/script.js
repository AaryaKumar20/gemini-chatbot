const chatWindow = document.getElementById("chat-window");
const chatForm = document.getElementById("chat-form");
const userInput = document.getElementById("user-input");

// Simple per-tab session id so the backend can keep chat history per session
const sessionId = "session-" + Math.random().toString(36).slice(2);

function addMessage(text, sender) {
  const div = document.createElement("div");
  div.className = `message ${sender}`;
  div.textContent = text;
  chatWindow.appendChild(div);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

chatForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const message = userInput.value.trim();
  if (!message) return;

  addMessage(message, "user");
  userInput.value = "";
  addMessage("...", "bot");
  const thinkingBubble = chatWindow.lastChild;

  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, session_id: sessionId }),
    });
    const data = await res.json();

    if (data.error) {
      thinkingBubble.textContent = `Error: ${data.error}`;
    } else {
      thinkingBubble.textContent = data.reply;
    }
  } catch (err) {
    thinkingBubble.textContent = "Error: could not reach server.";
  }
});

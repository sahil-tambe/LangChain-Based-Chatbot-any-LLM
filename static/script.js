const chatMessages = document.getElementById("chat-messages");
const chatForm = document.getElementById("chat-form");
const sessionInput = document.getElementById("session-id");
const messageInput = document.getElementById("message-input");
const sendButton = document.getElementById("send-button");
const clearButton = document.getElementById("clear-button");
const statusText = document.getElementById("status-text");

function removeEmptyState() {
    const emptyState = document.getElementById("empty-state");

    if (emptyState) {
        emptyState.remove();
    }
}

function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

function appendMessage(role, text) {
    removeEmptyState();

    const row = document.createElement("div");
    row.className = `message-row ${role}`;

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";
    bubble.textContent = text;

    row.appendChild(bubble);
    chatMessages.appendChild(row);
    scrollToBottom();

    return row;
}

function showErrorMessage(text) {
    appendMessage("assistant system", text);
}

function toggleLoading(isLoading) {
    sendButton.disabled = isLoading;
    clearButton.disabled = isLoading;
    statusText.textContent = isLoading ? "AI is thinking..." : "";
}

async function sendMessage() {
    const sessionId = sessionInput.value.trim();
    const message = messageInput.value.trim();

    if (!sessionId) {
        showErrorMessage("Session ID cannot be empty.");
        sessionInput.focus();
        return;
    }

    if (!message) {
        showErrorMessage("Message cannot be empty.");
        messageInput.focus();
        return;
    }

    appendMessage("user", message);
    messageInput.value = "";
    toggleLoading(true);

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                session_id: sessionId,
                message: message,
            }),
        });

        const data = await response.json();

        if (!response.ok || data.success === false) {
            appendMessage("assistant", data.error || "Something went wrong.");
            return;
        }

        appendMessage("assistant", data.reply || "No response received.");
    } catch (error) {
        appendMessage("assistant", "Unable to connect to the server.");
        console.error("Chat request failed:", error);
    } finally {
        toggleLoading(false);
        messageInput.focus();
    }
}

async function clearConversation() {
    const sessionId = sessionInput.value.trim();

    if (!sessionId) {
        showErrorMessage("Session ID cannot be empty.");
        sessionInput.focus();
        return;
    }

    clearButton.disabled = true;

    try {
        const response = await fetch("/clear", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                session_id: sessionId,
            }),
        });

        const data = await response.json();

        if (!response.ok || data.success === false) {
            appendMessage("assistant", data.error || "Unable to clear the conversation.");
            return;
        }

        chatMessages.innerHTML = "";
        const freshState = document.createElement("div");
        freshState.id = "empty-state";
        freshState.className = "empty-state";
        freshState.textContent = "Conversation cleared. Start a new message.";
        chatMessages.appendChild(freshState);
    } catch (error) {
        appendMessage("assistant", "Unable to connect to the server.");
        console.error("Clear request failed:", error);
    } finally {
        clearButton.disabled = false;
    }
}

chatForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    await sendMessage();
});

messageInput.addEventListener("keydown", async (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        await sendMessage();
    }
});

clearButton.addEventListener("click", async () => {
    await clearConversation();
});

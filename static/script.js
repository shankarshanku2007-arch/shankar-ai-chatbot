
const chatBox = document.getElementById("chat-box");
const messageInput = document.getElementById("message");
const sendBtn = document.getElementById("send-btn");

function displayMessage(message, sender) {
    const div = document.createElement("div");

    div.className = sender === "user"
        ? "user-message"
        : "bot-message";

    div.textContent = message;

    chatBox.appendChild(div);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = messageInput.value.trim();

    if (!message) return;

    displayMessage(message, "user");
    messageInput.value = "";

    sendBtn.disabled = true;

    const loading = document.createElement("div");
    loading.textContent = "SHANKAR AI is thinking...";
    loading.className = "bot-message";

    chatBox.appendChild(loading);

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        const data = await response.json();

        console.log("Received from Flask:", data);

        loading.remove();

        if (data.response) {
            displayMessage(data.response, "bot");
        } else {
            displayMessage(
                data.error || "AI did not return an answer.",
                "bot"
            );
        }

    } catch (error) {
        loading.remove();
        console.error(error);
        displayMessage("Error: " + error.message, "bot");

    } finally {
        sendBtn.disabled = false;
    }
}

sendBtn.addEventListener("click", sendMessage);

messageInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

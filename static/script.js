// script.js

// Handle sending messages from input
document.getElementById("sendBtn").addEventListener("click", sendMessage);
document.getElementById("userInput").addEventListener("keypress", function (e) {
    if (e.key === "Enter") sendMessage();
});

function sendMessage() {
    const userInput = document.getElementById("userInput");
    const message = userInput.value.trim();
    if (message === "") return;

    addMessage("You", message);
    userInput.value = "";

    fetch("/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: message }),
    })
        .then((response) => response.json())
        .then((data) => {
            addMessage("Bot", data.response);
            updateDeviceStatus(data.devices);
        })
        .catch((error) => {
            console.error("Error:", error);
        });
}

// Add messages to chat box
function addMessage(sender, text) {
    const chatBox = document.getElementById("chatBox");
    const messageElement = document.createElement("p");
    messageElement.innerHTML = `<strong>${sender}:</strong> ${text}`;
    chatBox.appendChild(messageElement);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Update device lights on the dashboard
function updateDeviceStatus(devices) {
    for (const device in devices) {
        const status = devices[device];
        const lightElement = document.getElementById(device);
        if (lightElement) {
            lightElement.style.backgroundColor = status === "on" ? "green" : "gray";
        }
    }
}

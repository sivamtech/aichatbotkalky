(function () {

    const chatHTML = `
    <div id="kalky-chat-widget">
        <div id="kalky-chat-header">Kalky Assistant</div>
        <div id="kalky-chat-body"></div>
        <input id="kalky-chat-input" placeholder="Ask about Kalky properties..." />
    </div>
    `;

    const style = `
    <style>
    #kalky-chat-widget {
        position: fixed;
        bottom: 20px;
        right: 20px;
        width: 300px;
        background: white;
        border: 1px solid #ccc;
        border-radius: 10px;
        font-family: Arial;
        z-index: 9999;
    }

    #kalky-chat-header {
        background: #007bff;
        color: white;
        padding: 10px;
        font-weight: bold;
    }

    #kalky-chat-body {
        height: 300px;
        overflow-y: auto;
        padding: 10px;
    }

    #kalky-chat-input {
        width: 100%;
        padding: 10px;
        border: none;
        border-top: 1px solid #ccc;
    }
    </style>
    `;

    document.body.insertAdjacentHTML("beforeend", chatHTML);
    document.head.insertAdjacentHTML("beforeend", style);

    const input = document.getElementById("kalky-chat-input");
    const body = document.getElementById("kalky-chat-body");

    input.addEventListener("keypress", async function (e) {

        if (e.key === "Enter") {

            const message = input.value;

            body.innerHTML += `<div><b>You:</b> ${message}</div>`;

            input.value = "";

            const response = await fetch("https://your-api-url/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message })
            });

            const data = await response.json();

            body.innerHTML += `<div><b>Bot:</b> ${data.reply}</div>`;

            body.scrollTop = body.scrollHeight;
        }
    });

})();

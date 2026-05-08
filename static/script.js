async function sendMessage() {
    let input = document.getElementById("userInput").value;

    if (!input) return;

    let response = await fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: input })
    });

    let data = await response.json();

    document.getElementById("chatbox").innerHTML += 
        `<p><b>You:</b> ${input}</p>
         <p><b>Bot:</b> ${data.reply}</p>`;

    document.getElementById("userInput").value = "";
}
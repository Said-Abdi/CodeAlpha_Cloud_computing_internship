document.getElementById('send-btn').addEventListener('click', sendMessage);
document.getElementById('user-input').addEventListener('keypress', function(e) {
    if (e.key === 'Enter') sendMessage();
});

function sendMessage() {
    const inputField = document.getElementById('user-input');
    const messageText = inputField.value.trim();

    if (messageText === '') return;

    // Render user message instantly
    appendMessage(messageText, 'user-message');
    inputField.value = '';

    // AJAX communication using Fetch API
    fetch('/get_response', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: messageText })
    })
    .then(response => response.json())
    .then(data => {
        appendMessage(data.response, 'bot-message');
    })
    .catch(error => {
        console.error('Error:', error);
        appendMessage('Error establishing connection to backend.', 'bot-message');
    });
}

function appendMessage(text, className) {
    const chatBox = document.getElementById('chat-box');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${className}`;
    messageDiv.textContent = text;
    chatBox.appendChild(messageDiv);
    
    // Auto Scroll down to the bottom
    chatBox.scrollTop = chatBox.scrollHeight;
}
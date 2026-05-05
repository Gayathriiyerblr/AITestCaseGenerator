const chatWindow = document.getElementById('chat-window');
const userInput = document.getElementById('user-input');
const generateBtn = document.getElementById('generate-btn');

function addMessage(content, type) {
    const msgDiv = document.createElement('div');
    msgDiv.classList.add('message', type);
    
    if(type === 'bot-msg') {
        msgDiv.innerHTML = marked.parse(content);
    } else {
        msgDiv.textContent = content;
    }
    
    chatWindow.appendChild(msgDiv);
    chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function handleGenerate() {
    const text = userInput.value.trim();
    if (!text) return;
    
    // Add user message
    addMessage(text, 'user-msg');
    userInput.value = '';
    
    // Loading state
    generateBtn.disabled = true;
    generateBtn.innerHTML = '<div class="loader"></div>';
    
    const loadingMsg = document.createElement('div');
    loadingMsg.classList.add('message', 'system-msg');
    loadingMsg.textContent = 'Generating test cases...';
    chatWindow.appendChild(loadingMsg);
    chatWindow.scrollTop = chatWindow.scrollHeight;

    try {
        const response = await fetch('http://127.0.0.1:8000/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ user_input: text })
        });
        
        chatWindow.removeChild(loadingMsg);
        
        const data = await response.json();
        
        if(data.status === 'success') {
            addMessage(data.test_cases, 'bot-msg');
        } else {
            addMessage('Error: ' + data.error_message, 'system-msg');
        }
    } catch (error) {
        chatWindow.removeChild(loadingMsg);
        addMessage('Failed to connect to the backend server. Is it running?', 'system-msg');
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = 'Generate';
    }
}

generateBtn.addEventListener('click', handleGenerate);

userInput.addEventListener('keydown', (e) => {
    if(e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        handleGenerate();
    }
});

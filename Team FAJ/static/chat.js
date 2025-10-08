
var socket = io(); 
const messagesDiv  = document.getElementById('messages');
const messageForm  = document.getElementById('message-form');
const messageInput = document.getElementById('message-input');
const chatForm  = document.getElementById("chatform");
socket.on('receive_message', function(data) {
    
    const messageElement = document.createElement('div');
    messageElement.className = 'message-bubble';
    
    messageElement.innerHTML = `<strong>${data.sender}:</strong> ${data.message}`;

    messagesDiv.appendChild(messageElement);
    

    messagesDiv.scrollTop = messagesDiv.scrollHeight;
});
messageForm.onsubmit = function(e) {
    
    e.preventDefault(); 
    
    const message = messageInput.value.trim();
    
    if (message) {
    
        socket.emit('send_message', {'msg': message});
        
    
        messageInput.value = '';
    }
};


socket.on('connect', function() {
    console.log('✅ Successfully connected to the anonymous chat server!');
});

socket.on('disconnect', function() {
    console.log('🛑 Disconnected from the chat server.');
});
chatForm.addEventListener('submit', (e) => {
  e.preventDefault();
  const user = userInput.value || 'anonymous';
  const text = textInput.value.trim();
  if (!text) return;
  socket.emit('send_message', { user, text });
  textInput.value = '';
  textInput.focus();
}); 
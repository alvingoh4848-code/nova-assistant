import os
import sys
import json
import time
import webbrowser
import threading
import requests
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import socket
from flask import Flask, render_template_string, request, Response, jsonify

# ==============================================================================
# NOVA AI - ULTIMATE EDITION (v9.0) - Unrestricted Intelligence
# ==============================================================================

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nova AI - Premium Assistant</title>
    
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <script src="https://cdn.jsdelivr.net/npm/marked/marked.min.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/styles/atom-one-dark.min.css">
    <script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.7.0/highlight.min.js"></script>
    
    <style>
        :root {
            --bg-app: #09090b;
            --bg-sidebar: #121215;
            --bg-chat: #18181b;
            --bg-input: rgba(30, 30, 35, 0.8);
            --text-primary: #f4f4f5;
            --text-secondary: #a1a1aa;
            --accent: #8b5cf6;
            --accent-hover: #7c3aed;
            --accent-glow: rgba(139, 92, 246, 0.3);
            --border: #27272a;
            --font-main: 'Outfit', sans-serif;
            --font-code: 'JetBrains Mono', monospace;
        }

        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { background-color: var(--bg-app); color: var(--text-primary); font-family: var(--font-main); display: flex; height: 100vh; overflow: hidden; }

        .sidebar { width: 280px; background-color: var(--bg-sidebar); display: flex; flex-direction: column; border-right: 1px solid var(--border); }
        .logo-container { padding: 24px 20px; display: flex; align-items: center; gap: 12px; font-size: 1.4rem; font-weight: 700; background: linear-gradient(135deg, #a78bfa, #8b5cf6, #6d28d9); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .logo-container i { -webkit-text-fill-color: #8b5cf6; }
        .new-chat-btn { margin: 0 20px 20px 20px; padding: 14px; background: linear-gradient(135deg, var(--accent), var(--accent-hover)); border: none; color: white; border-radius: 12px; font-size: 1rem; font-weight: 600; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 10px; transition: all 0.3s; box-shadow: 0 4px 15px var(--accent-glow); }
        .new-chat-btn:hover { transform: translateY(-2px); box-shadow: 0 6px 20px var(--accent-glow); }
        .menu-section { padding: 0 12px; flex: 1; }
        .menu-label { font-size: 0.75rem; text-transform: uppercase; color: var(--text-secondary); margin: 16px 12px 8px 12px; font-weight: 600; }
        .menu-item { padding: 12px; margin-bottom: 4px; border-radius: 8px; cursor: pointer; color: var(--text-secondary); display: flex; align-items: center; gap: 12px; transition: all 0.2s; }
        .menu-item:hover, .menu-item.active { background-color: rgba(139, 92, 246, 0.1); color: var(--accent); }
        .user-profile { padding: 20px; border-top: 1px solid var(--border); display: flex; align-items: center; gap: 12px; }
        .avatar-small { width: 36px; height: 36px; border-radius: 50%; background: linear-gradient(135deg, #3b82f6, #2dd4bf); display: flex; align-items: center; justify-content: center; font-weight: bold; }

        .main-content { flex: 1; display: flex; flex-direction: column; background-color: var(--bg-chat); position: relative; }
        .top-bar { height: 60px; border-bottom: 1px solid var(--border); display: flex; align-items: center; justify-content: space-between; padding: 0 24px; background: rgba(24, 24, 27, 0.8); }
        .model-badge { background: rgba(139, 92, 246, 0.15); color: #a78bfa; padding: 6px 12px; border-radius: 20px; font-size: 0.85rem; font-weight: 600; border: 1px solid rgba(139, 92, 246, 0.2); }
        .chat-container { flex: 1; overflow-y: auto; padding: 40px 20px; display: flex; flex-direction: column; align-items: center; scroll-behavior: smooth; }

        .message-row { width: 100%; max-width: 800px; display: flex; gap: 20px; padding: 24px 0; animation: slideUp 0.3s ease; border-bottom: 1px solid rgba(255,255,255,0.02); }
        .msg-avatar { width: 38px; height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }
        .msg-avatar.user { background: #3f3f46; color: white; }
        .msg-avatar.ai { background: linear-gradient(135deg, var(--accent), #6d28d9); color: white; box-shadow: 0 0 15px var(--accent-glow); }
        .msg-content { flex: 1; line-height: 1.7; overflow-x: auto; }
        
        .chat-image { max-width: 100%; max-height: 300px; border-radius: 12px; margin-top: 10px; border: 1px solid var(--border); }
        .msg-content pre { background: #09090b; padding: 16px; border-radius: 12px; border: 1px solid var(--border); margin: 16px 0; overflow-x: auto; }
        .msg-content code { font-family: var(--font-code); background: rgba(255,255,255,0.1); padding: 2px 6px; border-radius: 4px; }
        .msg-content pre code { background: transparent; padding: 0; }

        .input-wrapper { padding: 24px 20px; background: linear-gradient(180deg, transparent, var(--bg-chat) 30%); display: flex; justify-content: center; }
        .input-box { width: 100%; max-width: 800px; position: relative; background: var(--bg-input); border: 1px solid var(--border); border-radius: 16px; display: flex; align-items: flex-end; padding: 8px 12px; transition: all 0.3s; }
        .input-box:focus-within { border-color: var(--accent); box-shadow: 0 0 0 2px var(--accent-glow); }

        textarea { flex: 1; background: transparent; border: none; color: var(--text-primary); resize: none; padding: 12px 8px; font-size: 1rem; font-family: var(--font-main); max-height: 200px; outline: none; }
        
        .action-btn { background: transparent; color: var(--text-secondary); border: none; width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.2s; margin-bottom: 4px; }
        .action-btn:hover { background: rgba(255,255,255,0.1); color: var(--text-primary); }
        .action-btn.recording { color: #ef4444; animation: pulse 1.5s infinite; }
        .send-btn { background: var(--accent); color: white; width: 42px; height: 42px; border-radius: 10px; margin-bottom: 2px; margin-left: 8px; }
        .send-btn:hover:not(:disabled) { background: var(--accent-hover); transform: scale(1.05); }
        .send-btn:disabled { background: var(--border); cursor: not-allowed; }

        @keyframes pulse { 0% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.1); opacity: 0.7; } 100% { transform: scale(1); opacity: 1; } }
        @keyframes slideUp { from { opacity: 0; transform: translateY(15px); } to { opacity: 1; transform: translateY(0); } }
        .typing-dots span { display: inline-block; width: 8px; height: 8px; background-color: var(--text-secondary); border-radius: 50%; animation: bounce 1.4s infinite ease-in-out both; margin: 0 2px; }
        @keyframes bounce { 0%, 80%, 100% { transform: scale(0); } 40% { transform: scale(1); } }

        ::-webkit-scrollbar { width: 8px; }
        ::-webkit-scrollbar-thumb { background: #3f3f46; border-radius: 4px; }
    </style>
</head>
<body>

    <div class="sidebar">
        <div class="logo-container"><i class="fa-solid fa-bolt"></i> Nova AI</div>
        <button class="new-chat-btn" onclick="clearChat()"><i class="fa-solid fa-plus"></i> New Chat</button>
        <div class="menu-section">
            <div class="menu-label">Recent</div>
            <div class="menu-item active"><i class="fa-regular fa-message"></i> Current Session</div>
            <div class="menu-label" style="margin-top: 30px;">Tools</div>
            <div class="menu-item" onclick="useSuggestion('Get the latest world news')"><i class="fa-solid fa-newspaper"></i> Live News</div>
            <div class="menu-item"><i class="fa-solid fa-microphone"></i> Voice Mode</div>
            <div class="menu-item"><i class="fa-solid fa-camera"></i> Vision Mode</div>
        </div>
        <div class="user-profile"><div class="avatar-small">U</div><div><div style="font-size: 0.9rem; font-weight: 600;">User</div><div style="font-size: 0.75rem; color: var(--text-secondary);">Turbo Plan</div></div></div>
    </div>

    <div class="main-content">
        <div class="top-bar">
            <div style="font-weight: 600;">Nova AI</div>
            <div class="model-badge"><i class="fa-solid fa-bolt"></i> Nova-Intellect (Turbo)</div>
        </div>

        <div class="chat-container" id="chat-container">
            <div class="message-row">
                <div class="msg-avatar ai"><i class="fa-solid fa-robot"></i></div>
                <div class="msg-content">
                    <p>Hello! I am Nova AI. I can answer <b>any</b> question you throw at me. Try asking a complex coding question or click "Live News" to get today's headlines!</p>
                </div>
            </div>
        </div>

        <div class="input-wrapper">
            <div class="input-box">
                <input type="file" id="camera-input" accept="image/*" capture="environment" style="display: none;" onchange="handleImageUpload(event)">
                
                <button class="action-btn" onclick="document.getElementById('camera-input').click()" title="Upload or Take Photo">
                    <i class="fa-solid fa-camera"></i>
                </button>
                
                <button class="action-btn" id="mic-btn" onclick="toggleMic()" title="Speak to Nova">
                    <i class="fa-solid fa-microphone"></i>
                </button>

                <textarea id="user-input" rows="1" placeholder="Message Nova AI..." onkeydown="handleKeyDown(event)" oninput="autoResize(this)"></textarea>
                
                <button class="send-btn" id="send-btn" onclick="sendMessage()">
                    <i class="fa-solid fa-arrow-up"></i>
                </button>
            </div>
        </div>
    </div>

    <script>
        let isGenerating = false;
        let isRecording = false;
        let currentImageBase64 = null;
        
        const chatContainer = document.getElementById('chat-container');
        const userInput = document.getElementById('user-input');
        const sendBtn = document.getElementById('send-btn');
        const micBtn = document.getElementById('mic-btn');

        marked.setOptions({
            highlight: function(code, lang) {
                if (lang && hljs.getLanguage(lang)) return hljs.highlight(code, { language: lang }).value;
                return hljs.highlightAuto(code).value;
            },
            breaks: true
        });

        function autoResize(textarea) {
            textarea.style.height = 'auto';
            textarea.style.height = (textarea.scrollHeight) + 'px';
        }

        function handleKeyDown(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        }

        function useSuggestion(text) {
            userInput.value = text;
            sendMessage();
        }

        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        let recognition = null;

        if (SpeechRecognition) {
            recognition = new SpeechRecognition();
            recognition.continuous = false;
            recognition.interimResults = false;

            recognition.onstart = function() {
                isRecording = true;
                micBtn.classList.add('recording');
                userInput.placeholder = "Listening...";
            };

            recognition.onresult = function(event) {
                const transcript = event.results[0][0].transcript;
                userInput.value += transcript + " ";
                autoResize(userInput);
            };

            recognition.onend = function() {
                isRecording = false;
                micBtn.classList.remove('recording');
                userInput.placeholder = "Message Nova AI...";
                userInput.focus();
            };
        }

        function toggleMic() {
            if (!recognition) {
                alert("Your browser doesn't support voice recognition. Please use Google Chrome.");
                return;
            }
            if (isRecording) {
                recognition.stop();
            } else {
                recognition.start();
            }
        }

        function handleImageUpload(event) {
            const file = event.target.files[0];
            if (!file) return;

            const reader = new FileReader();
            reader.onload = function(e) {
                currentImageBase64 = e.target.result;
                appendMessage('user', '[Image Uploaded]', currentImageBase64);
                userInput.value = "What do you see in this image?";
                sendMessage(true); 
            };
            reader.readAsDataURL(file);
        }

        function clearChat() {
            if (isGenerating) return;
            chatContainer.innerHTML = `
                <div class="message-row">
                    <div class="msg-avatar ai"><i class="fa-solid fa-robot"></i></div>
                    <div class="msg-content"><p>Chat cleared. How can I help you?</p></div>
                </div>`;
            currentImageBase64 = null;
        }

        function appendMessage(role, text, imageBase64 = null) {
            const row = document.createElement('div');
            row.className = 'message-row';
            
            const avatar = document.createElement('div');
            avatar.className = `msg-avatar ${role}`;
            avatar.innerHTML = role === 'user' ? '<i class="fa-solid fa-user"></i>' : '<i class="fa-solid fa-robot"></i>';
            
            const content = document.createElement('div');
            content.className = 'msg-content';
            
            if (role === 'user') {
                content.textContent = text;
                if (imageBase64) {
                    const img = document.createElement('img');
                    img.src = imageBase64;
                    img.className = 'chat-image';
                    content.appendChild(img);
                }
            } else if (text) {
                content.innerHTML = text;
            }

            row.appendChild(avatar);
            row.appendChild(content);
            chatContainer.appendChild(row);
            chatContainer.scrollTop = chatContainer.scrollHeight;
            return content;
        }

        async function sendMessage(isImageContext = false) {
            const text = userInput.value.trim();
            if ((!text && !currentImageBase64) || isGenerating) return;

            userInput.value = '';
            autoResize(userInput);
            userInput.focus();
            
            if (!isImageContext) {
                appendMessage('user', text);
            }
            
            const imgContext = currentImageBase64;
            currentImageBase64 = null;

            isGenerating = true;
            sendBtn.disabled = true;
            
            const aiContentDiv = appendMessage('ai', '<div class="typing-dots"><span></span><span></span><span></span></div>');
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ 
                        message: text,
                        image: imgContext 
                    })
                });

                if (!response.ok) throw new Error("Server responded with error");

                const reader = response.body.getReader();
                const decoder = new TextDecoder();
                let aiText = "";
                let isFirstChunk = true;

                while (true) {
                    const { done, value } = await reader.read();
                    if (done) break;
                    const chunk = decoder.decode(value, { stream: true });
                    
                    if (isFirstChunk) {
                        aiContentDiv.innerHTML = ""; 
                        isFirstChunk = false;
                    }
                    aiText += chunk;
                    aiContentDiv.innerHTML = marked.parse(aiText);
                    chatContainer.scrollTop = chatContainer.scrollHeight;
                }

            } catch (error) {
                aiContentDiv.innerHTML = `<span style="color: #ff5555">Error: Connection to AI failed. Please try again.</span>`;
            } finally {
                isGenerating = false;
                sendBtn.disabled = false;
            }
        }
        
        window.onload = () => { userInput.focus(); };
    </script>
</body>
</html>
"""

def get_live_news(topic="world"):
    """Fetches the latest 5 headlines from Google News RSS."""
    try:
        url = f"https://news.google.com/rss/search?q={urllib.parse.quote(topic)}&hl=en-US&gl=US&ceid=US:en"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=10) as response:
            xml_data = response.read()
        
        root = ET.fromstring(xml_data)
        headlines = []
        for item in root.findall('.//item')[:5]:
            title = item.find('title').text
            title = title.rsplit(' - ', 1)[0]
            headlines.append(f"- {title}")
            
        return "\n".join(headlines)
    except Exception as e:
        return ""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    image_data = data.get('image')

    if not user_message and not image_data:
        return jsonify({"error": "Empty message"}), 400

    def generate():
        try:
            # 1. SMART NEWS DETECTION
            news_context = ""
            if "news" in user_message.lower() or "headlines" in user_message.lower():
                # Clean the prompt to extract just the subject (e.g., "spacex" instead of "tell me about spacex news")
                search_term = user_message.lower()
                for word in ["tell me about", "what is the latest on", "latest news about", "news about", "latest", "news", "headlines", "on", "for"]:
                    search_term = search_term.replace(word, "")
                search_term = search_term.strip()
                if not search_term: search_term = "world"

                news_data = get_live_news(search_term)
                if news_data:
                    news_context = f"\n[Live News Headlines for '{search_term}':\n{news_data}\n]"

            # 2. MASTER SYSTEM PROMPT (Answers anything, uses news if available)
            system_prompt = (
                "You are Nova AI, a genius-level AI assistant. You can answer ANY question, "
                "whether it is highly complex programming, deep logic, or simple trivia. "
                "Answer directly and accurately. If live news headlines are provided below, "
                "use them to inform your answer. If they are irrelevant, ignore them and use your own vast knowledge."
            )
            
            user_content = user_message
            if image_data:
                user_content = f"[User uploaded an image and asks: {user_message}]"

            if news_context:
                user_content += f"\n\n{news_context}"

            # 3. BUILD POST PAYLOAD (Bypasses URL length limits, fixes the 404 error)
            payload = {
                "model": "openai",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content}
                ],
                "stream": True
            }
            
            # 4. CONNECT VIA POST (Super Fast, Unlimited length)
            headers = {"Content-Type": "application/json"}
            response = requests.post("https://text.pollinations.ai/", json=payload, headers=headers, stream=True, timeout=60)
            response.raise_for_status()
            
            # 5. STREAM RESPONSE
            for line in response.iter_lines():
                if line:
                    decoded = line.decode('utf-8')
                    if decoded.startswith("data: "):
                        data_str = decoded[6:]
                        if data_str.strip() == "[DONE]": break
                        try:
                            chunk = json.loads(data_str)
                            content = chunk["choices"][0]["delta"].get("content", "")
                            if content:
                                yield content
                        except:
                            pass
                
        except Exception as e:
            yield f"\n\n**System Error:** {str(e)}"

    return Response(generate(), mimetype='text/plain')

def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
    except Exception:
        ip = '127.0.0.1'
    finally:
        s.close()
    return ip

def open_browser():
    time.sleep(1.5)
    webbrowser.open('http://127.0.0.1:5000')

if __name__ == '__main__':
    local_ip = get_local_ip()
    print("====================================================================")
    print("  NOVA AI - INTELLECT EDITION (v9.0)")
    print("====================================================================")
    print(f"  PC Access:    http://127.0.0.1:5000")
    print(f"  PHONE Access: http://{local_ip}:5000")
    print("====================================================================")
    
    threading.Thread(target=open_browser, daemon=True).start()
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
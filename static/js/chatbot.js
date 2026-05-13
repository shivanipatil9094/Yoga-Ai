// ═══════════════════════════════════════════════════════════
//  SMART CHATBOT — upgraded UI + NLP-backed responses
// ═══════════════════════════════════════════════════════════

let chatOpen = false;

function toggleChatbot() {
    const panel = document.getElementById('chatbotPanel');
    const badge = document.getElementById('chatBadge');
    chatOpen = !chatOpen;
    panel.classList.toggle('open', chatOpen);
    if (chatOpen) {
        badge.style.display = 'none';
        setTimeout(() => document.getElementById('chatInput').focus(), 200);
    }
}

async function sendChat() {
    const input = document.getElementById('chatInput');
    const msg   = input.value.trim();
    if (!msg) return;

    appendUserMessage(msg);
    input.value    = '';
    input.disabled = true;

    const typingId = appendTyping();

    try {
        const res  = await fetch('/api/chatbot', {
            method:  'POST',
            headers: { 'Content-Type': 'application/json' },
            body:    JSON.stringify({ message: msg })
        });
        const data = await res.json();
        removeTyping(typingId);
        appendBotMessage(data.response, data.quick_actions || []);
    } catch (e) {
        removeTyping(typingId);
        appendBotMessage('Connection issue. Please try again! 🙏', []);
    } finally {
        input.disabled = false;
        input.focus();
    }
}

function sendSuggestion(text) {
    document.getElementById('chatInput').value = text;
    sendChat();
}

// ── Message builders ─────────────────────────────────────
function appendUserMessage(text) {
    const c = document.getElementById('chatMessages');
    const d = document.createElement('div');
    d.className = 'chat-msg user';
    d.innerHTML = `<div>
        <div class="msg-bubble">${escapeHtml(text)}</div>
        <div class="msg-time">${getTime()}</div>
    </div>`;
    c.appendChild(d);
    c.scrollTop = c.scrollHeight;
}

function appendBotMessage(text, quickActions) {
    const c = document.getElementById('chatMessages');
    const d = document.createElement('div');
    d.className = 'chat-msg bot';

    const formatted = formatMarkdown(text);
    let actHtml = '';
    if (quickActions && quickActions.length) {
        actHtml = '<div class="chat-quick-actions">' +
            quickActions.map(a => `<a href="${a.url}" class="chat-quick-btn">&#9654; ${escapeHtml(a.label)}</a>`).join('') +
            '</div>';
    }

    d.innerHTML = `<div>
        <div class="msg-bubble">${formatted}${actHtml}</div>
        <div class="msg-time">${getTime()}</div>
    </div>`;
    c.appendChild(d);
    c.scrollTop = c.scrollHeight;
}

function appendTyping() {
    const c = document.getElementById('chatMessages');
    const id = 'typing-' + Date.now();
    const d  = document.createElement('div');
    d.className = 'chat-msg bot'; d.id = id;
    d.innerHTML = '<div class="msg-bubble typing-msg"><span class="dot"></span><span class="dot"></span><span class="dot"></span></div>';
    c.appendChild(d); c.scrollTop = c.scrollHeight;
    injectTypingStyle();
    return id;
}

function removeTyping(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

// ── Markdown formatter ───────────────────────────────────
function formatMarkdown(t) {
    return t
        .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
        .replace(/\*(.*?)\*/g,     '<em>$1</em>')
        .replace(/^• (.+)$/gm,    '<div class="chat-bullet">&#8226; $1</div>')
        .replace(/^(\d+)\. (.+)$/gm, '<div class="chat-bullet"><strong>$1.</strong> $2</div>')
        .replace(/\n\n/g, '<br><br>')
        .replace(/\n/g, '<br>');
}

function escapeHtml(t) {
    return t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
}

function getTime() {
    return new Date().toLocaleTimeString([],{hour:'2-digit',minute:'2-digit'});
}

function injectTypingStyle() {
    if (document.getElementById('chatTypingStyle')) return;
    const s = document.createElement('style');
    s.id = 'chatTypingStyle';
    s.textContent = `
        .typing-msg{display:flex;align-items:center;gap:5px;padding:12px 16px !important}
        .dot{width:7px;height:7px;border-radius:50%;background:#00C896;
             animation:dotPulse 1.3s infinite ease-in-out;display:inline-block}
        .dot:nth-child(2){animation-delay:.2s}.dot:nth-child(3){animation-delay:.4s}
        @keyframes dotPulse{0%,80%,100%{transform:scale(0.7);opacity:0.4}40%{transform:scale(1);opacity:1}}
        .chat-bullet{margin:2px 0;line-height:1.6}
        .chat-quick-actions{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
        .chat-quick-btn{display:inline-flex;align-items:center;gap:4px;
            background:rgba(0,200,150,0.12);border:1px solid rgba(0,200,150,0.35);
            color:#00C896;border-radius:50px;padding:5px 12px;font-size:0.75rem;
            font-weight:600;cursor:pointer;transition:all 0.2s;text-decoration:none}
        .chat-quick-btn:hover{background:rgba(0,200,150,0.22);transform:translateY(-1px)}
        .msg-time{font-size:0.6rem;color:#484F58;margin-top:3px;padding:0 2px}
        .chat-msg.user .msg-time{text-align:right}
    `;
    document.head.appendChild(s);
}

document.addEventListener('DOMContentLoaded', () => {
    const input = document.getElementById('chatInput');
    if (input) input.addEventListener('keypress', e => {
        if (e.key === 'Enter') { e.preventDefault(); sendChat(); }
    });
});

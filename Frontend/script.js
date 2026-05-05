const API_URL = "http://127.0.0.1:5500/chat";

async function sendMessage() {
    const input = document.getElementById("input");
    const chat = document.getElementById("chat");
    const userText = input.value.trim();
    if (!userText) return;

    chat.innerHTML += `
        <div class="message user">
            <strong>You</strong>
            <p>${escapeHtml(userText)}</p>
        </div>
    `;
    input.value = "";

    const aiMsg = document.createElement("div");
    aiMsg.className = "message ai";
    aiMsg.innerHTML = "<strong>AI Assistant</strong><p>Analyzing...</p>";
    chat.appendChild(aiMsg);

    const startTime = Date.now();

    try {
        const res = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: userText })
        });

        const data = await res.json();
        const elapsed = ((Date.now() - startTime) / 1000).toFixed(2);

        aiMsg.innerHTML = `
            <strong>AI Assistant</strong>
            <p>${safeStr(data.response)}</p>
        `;

        updatePanel(data, elapsed);

    } catch {
        aiMsg.innerHTML = "<p style='color:red'>Backend not running</p>";
    }
}

// 🔥 FIXED PANEL
function updatePanel(data, elapsed) {

    let tox = parseScore(data.toxicity_score);
    let sen = parseScore(data.sentiment_score);

    let toxPct = Math.round(tox * 100);
    let senPct = Math.round(sen * 100);

    // TOXICITY
    updateBar("toxicity-bar", "toxicity-pct", toxPct,
        tox > 0.7 ? "#ff4757" :
        tox > 0.3 ? "#ffa502" : "#00d4aa"
    );

    // SENTIMENT
    updateBar("sentiment-bar", "sentiment-pct", senPct,
        sen > 0.6 ? "#00d4aa" :
        sen > 0.3 ? "#3498db" : "#ff4757"
    );

    // INTENT
    document.getElementById("intent-box").innerText =
        safeStr(data.intent);

    // POLICY
    document.getElementById("policy-title").innerText =
        safeStr(data.action).toUpperCase();

    document.getElementById("policy-desc").innerText =
        safeStr(data.explanation);

    document.getElementById("confidence-text").innerText =
        "Confidence: " + (data.confidence || 98) + "%";

    document.getElementById("time-text").innerText =
        "Time: " + elapsed + "s";

    // REASON
    document.getElementById("reasoning-text").innerText =
        safeStr(data.reasons);
}

// 🔥 BAR FIX
function updateBar(barId, pctId, percent, color) {
    const bar = document.getElementById(barId);
    const pct = document.getElementById(pctId);

    if (bar) {
        bar.style.width = percent + "%";
        bar.style.background = color;
    }

    if (pct) {
        pct.innerText = percent + "%";
    }
}

// 🔥 BEST PARSER (FIXES YOUR BUG)
function parseScore(val) {
    if (val === null || val === undefined) return 0;

    if (typeof val === "number") return Math.min(val, 1);

    let cleaned = String(val).replace(/[^\d.]/g, "");
    let num = parseFloat(cleaned);

    return isNaN(num) ? 0 : Math.min(num, 1);
}

// 🔥 FIX OBJECT DISPLAY
function safeStr(val) {
    if (!val) return "-";

    if (typeof val === "object") {
        return Object.entries(val)
            .map(([k, v]) => `${k}: ${v}`)
            .join(" | ");
    }

    return String(val);
}

function escapeHtml(str) {
    return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
}

function scrollChat(chat) {
    setTimeout(() => chat.scrollTop = chat.scrollHeight, 50);
}

// ENTER KEY
document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("input").addEventListener("keydown", e => {
        if (e.key === "Enter") {
            e.preventDefault();
            sendMessage();
        }
    });
});
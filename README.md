# 🔺 PICHUK — AI-Powered Desktop Assistant (Windows)

PICHUK is an **AI-powered desktop assistant** built in Python that combines  
**Large Language Models (LLMs)**, **voice interaction**, **natural language understanding**,  
and **system automation** into a single modular application.

This is not just a Python automation script — it is an **agentic AI system** capable of  
reasoning, generating content, and executing actions on the operating system.

---

## 🖥️ User Interface (Live Screenshot)

Below is the actual running UI of the assistant:

![PICHUK UI](assets/pichuk_ui.png)

---

## 🧠 Where the AI Is (Very Important)

This project uses **AI in multiple layers**, not just one place.

---

### 1️⃣ Large Language Model (Core Intelligence)

**File:** `core/llm_client.py`

The LLM is used for:

- Answering questions  
- Explaining concepts  
- Writing essays, notes, and messages  
- Generating text dynamically for typing or clipboard actions  
- Acting as a fallback when no tool matches  

**Example flow:**


User: "Write a short note about deep learning"
→ Sent to LLM
→ AI generates content
→ Output is typed or copied automatically

2️⃣ Natural Language Intent Understanding

File: core/intent_parser.py

This layer converts free-form human language into structured, machine-readable intents.
```
"open chrome"        → open_app
"close notepad"      → close_app
"new tab"            → tab_control
"write an essay"     → ai_generation
```

This is rule-based NLP combined with LLM fallback, a common real-world AI pattern.

3️⃣ Agentic Orchestration (AI + Tools)

```
File: core/orchestrator.py
```

The orchestrator:

Receives parsed intent

Decides whether to execute a tool or ask the LLM

Manages application state (thinking, speaking, idle)

Connects AI reasoning with real system actions

```
Voice / Text Input
        ↓
Speech-to-Text
        ↓
Intent Parser
        ↓
Orchestrator
   ├── Tool Execution
   └── LLM Reasoning
        ↓
Text-to-Speech + GUI

```

This makes the assistant agentic, not reactive.

4️⃣ Voice AI Interface

Files:
```
core/stt_engine.py

core/tts_engine.py
```
Capabilities:

Speech-to-Text for commands

Text-to-Speech for responses

Hotkey-based voice triggering

Real-time voice interaction
```
📁 Project Structure
personal_ai_assistant/
├── core/
│   ├── orchestrator.py
│   ├── intent_parser.py
│   ├── llm_client.py
│   ├── stt_engine.py
│   └── tts_engine.py
│
├── tools/
│   ├── app/
│   ├── browser/
│   ├── file/
│   ├── filesystem/
│   ├── messaging/
│   ├── navigation/
│   ├── system/
│   ├── web/
│   └── writing/
│
├── gui/
│   └── main_window.py
│
├── assets/
│   └── pichuk_ui.png
│
├── main.py
├── requirements.txt
└── README.md
```
🚀 How to Run
```
python main.py
```
Activate voice input using:
```
Ctrl + Space
```
🔮 Future Enhancements

Wake-word detection

Long-term memory

Multi-step planning

Plugin system

Messaging automation (WhatsApp, etc.)

Cross-platform support

📜 License
```
MIT License © 2026
```



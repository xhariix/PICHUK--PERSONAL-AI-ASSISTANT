# 🔺 PICHUK — AI-Powered Desktop Assistant (Windows)

PICHUK is an **AI-powered desktop assistant** built in Python that combines  
**Large Language Models (LLMs)**, **voice interaction**, **natural language understanding**,  
and **system automation** into a single modular application.

This is not just a Python automation script — it is an **agentic AI system** capable of  
reasoning, generating content, and executing actions on the operating system.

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

```text
User: "Write a short note about deep learning"
→ Sent to LLM
→ AI generates content
→ Output is typed or copied automatically
```

---

### 2️⃣ Natural Language Intent Understanding

**File:** `core/intent_parser.py`

This layer converts free-form human language into structured, machine-readable intents.

**Examples:**

```text
"open chrome"        → open_app
"close notepad"      → close_app
"new tab"            → tab_control
"write an essay"     → ai_generation
```

This is **rule-based NLP combined with LLM fallback**, a common real-world AI pattern.

---

### 3️⃣ Agentic Orchestration (AI + Tools)

**File:** `core/orchestrator.py`

The orchestrator:

- Receives parsed intent  
- Decides whether to:
  - Execute a tool  
  - Ask the LLM  
- Manages application state (thinking, speaking, idle)  
- Connects AI reasoning with real system actions  

**High-level pipeline:**

```text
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

This makes the assistant **agentic**, not reactive.

---

### 4️⃣ Voice AI Interface

**Files:**

- `core/stt_engine.py`
- `core/tts_engine.py`

Capabilities:

- Speech-to-Text for commands  
- Text-to-Speech for responses  
- Hotkey-based voice triggering  
- Real-time voice interaction  

---

## 🖥️ User Interface

The assistant includes a **custom GUI** with animated state changes  
to reflect states like listening, thinking, and speaking.

To add screenshots:

```markdown
![PICHUK Interface](assets/pichuk_ui.png)
```

---

## 📁 Project Structure

```text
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
├── main.py
├── requirements.txt
└── README.md
```

---

## 🛠️ What the Assistant Can Do

### Application Control
- Open / Close / Restart applications  
- Switch between running apps  
- Check if an app is running  

### System Control
- Volume and brightness control  
- Wi-Fi / network toggles  
- Screenshots  
- Screen recording  

### Writing & AI Generation
- Generate essays  
- Generate notes  
- Type AI-generated text into applications  
- Copy AI-generated text to clipboard  

### Browser & Navigation
- Open websites  
- Google search  
- Open new tabs  
- Close / switch tabs (global)  

### File System
- Create / delete files and folders  
- Read and update files  
- Search files  
- Move and rename folders  

### Voice Interaction
- Speech-to-Text commands  
- Text-to-Speech responses  
- Hands-free operation  

---

## 🚀 How to Run

```bash
python main.py
```

Use:

```text
Ctrl + Space
```

to activate voice input.

---

## 🔮 Future Enhancements

- Wake-word detection  
- Long-term memory  
- Multi-step planning  
- Plugin system  
- Messaging automation (WhatsApp, etc.)  
- Cross-platform support  

---

## 🤝 Contributions

Contributions, ideas, and collaborations are welcome.  
This project is actively evolving.

---

## 📜 License

MIT License

Copyright (c) 2026

Permission is hereby granted, free of charge, to any person obtaining a copy  
of this software and associated documentation files (the "Software"), to deal  
in the Software without restriction, including without limitation the rights  
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell  
copies of the Software, and to permit persons to whom the Software is  
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all  
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR  
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,  
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE  
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER  
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,  
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE  
SOFTWARE.

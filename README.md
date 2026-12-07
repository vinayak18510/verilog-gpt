# Verilog-GPT: Enterprise VLSI AI Studio & RAG Assistant

An enterprise-grade, full-stack AI platform designed for digital design engineers, VLSI students, and FPGA developers to query Verilog syntax, design finite state machines (FSMs), and synthesize hardware description code instantly.

---

## 🚀 Features
- **Neural HDL Synthesis Studio:** Custom cyberpunk UI with preset prompt chips, vector retrieval status inspectors, and syntax-highlighted code output.
- **Interactive FSM State Machine Simulator:** Real-time visual state transition simulator directly in the browser.
- **Indexed Knowledge Base:** Searchable archive of hardware modules (Counters, FSMs, Multiplexers, Flip-Flops).
- **RAG Architecture:** Built with Python, LangChain, ChromaDB, and Hugging Face sentence-transformers.

---

## 🏃‍♂️ How to Run

### Option 1: Full-Stack Web Studio (Recommended & Instant)
Double-click `index.html` or run a local web server in the folder:
```bash
python -m http.server 8000
```
Then open `http://localhost:8000` in your browser.

### Option 2: Python / Streamlit Backend
```bash
pip install -r requirements.txt
streamlit run app.py
```
---
*Built for ECE & Data Science student portfolios.*

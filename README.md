# 🚀 GitHub Repo Analyzer – AI Multi-Agent System

An AI-powered tool that analyzes any public GitHub repository and automatically generates:

- Code architecture explanation  
- Bug & security analysis  
- Professional README  
- Unit test cases  

Built using **CrewAI multi-agent framework** and **Groq LLM**.

---

## ✨ Features

✅ Understands full repository structure  
✅ Detects:
- Logical bugs  
- Security vulnerabilities  
- Bad coding practices  
- Performance issues  

✅ Generates:
- Professional README  
- Pytest unit tests  
- Architecture documentation  

✅ Works with any public GitHub repository URL

---

## 🧠 Agents Used

| Agent | Responsibility |
|-----|----------------|
| Code Reader | Understand repo architecture & features |
| Bug Finder | Detect bugs & security issues |
| Doc Writer | Generate README documentation |
| Test Generator | Create pytest test cases |

---

## 🛠 Tech Stack

- Python  
- CrewAI  
- Groq LLM  
- Requests  
- LiteLLM  
- Pytest (generated tests)

---

## 📦 Installation

1. **Clone the repository**

```bash
git clone https://github.com/YourUsername/Github-Repo-Analyser.git
cd Github-Repo-Analyser

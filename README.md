<div align="center">

# 🤖 Multi-Agent Research System

### An AI-powered pipeline that automates the entire research process — from topic discovery to peer-reviewed paper generation.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Google Generative AI](https://img.shields.io/badge/Google%20Generative%20AI-Enabled-orange?style=for-the-badge&logo=google)](https://ai.google.dev/)
[![Google ADK](https://img.shields.io/badge/Google%20ADK-Integrated-red?style=for-the-badge&logo=google)](https://ai.google.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)]()

</div>

---


## 📌 About the Project

The **Multi-Agent Research System** is an intelligent, fully automated research assistant built using a **multi-agent architecture**. Instead of relying on a single AI model to handle everything, this system distributes the research workflow across **four specialized AI agents** — each an expert in its own stage.

This approach results in:
- 🎯 **Higher accuracy** — each agent focuses on one task
- ⚡ **Faster output** — parallel and sequential processing
- 📊 **Better quality** — built-in review and feedback loop
- 🔄 **Scalability** — easy to add new agents or modify existing ones

Whether you're a student, researcher, or professional, this system dramatically reduces the time needed to produce well-structured, peer-reviewed research content.

---

## ⚙️ How It Works

The system follows a **sequential pipeline** where each agent passes its output to the next:

```
User Input (Area of Interest)
        ↓
[Topic Suggester Agent]  →  Suggests 3–5 high-potential topics
        ↓
User selects a topic
        ↓
[Researcher Agent]       →  Deep dives into the topic, gathers facts & context
        ↓
[Writer Agent]           →  Drafts a structured research paper from gathered data
        ↓
[Reviewer Agent]         →  Reviews the draft and gives improvement feedback
        ↓
Final Output: Draft Paper + Review Report
```

---

## 🧠 Agents Overview

| # | Agent | Description | Input | Output |
|---|---|---|---|---|
| 1 | 🔍 **Topic Suggester** | Analyzes the user's area of interest and suggests high-impact, feasible research topics with justification | Area of interest (text) | List of 3–5 research topics with descriptions |
| 2 | 📚 **Researcher** | Conducts deep research on the selected topic — gathers methodologies, background, recent trends, and key findings | Selected topic | Structured research notes & references |
| 3 | ✍️ **Writer** | Takes the research notes and produces a well-formatted paper draft with title, abstract, introduction, methodology, results, conclusion | Research notes | Full paper draft in Markdown |
| 4 | 🔎 **Reviewer** | Acts as a peer reviewer — evaluates clarity, depth, structure, and academic quality, then provides actionable feedback | Paper draft | Review report with scores & suggestions |

---

## 🔄 Agent Workflow Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    MULTI-AGENT PIPELINE                      │
│                                                              │
│  ┌──────────┐    ┌──────────┐    ┌────────┐    ┌─────────┐ │
│  │  TOPIC   │    │RESEARCHER│    │ WRITER │    │REVIEWER │ │
│  │SUGGESTER │───▶│  AGENT   │───▶│ AGENT  │───▶│  AGENT  │ │
│  │          │    │          │    │        │    │         │ │
│  │ Suggests │    │ Gathers  │    │ Drafts │    │ Reviews │ │
│  │  Topics  │    │ Research │    │  Paper │    │ & Rates │ │
│  └──────────┘    └──────────┘    └────────┘    └─────────┘ │
│       ▲                                              │       │
│       │                                              ▼       │
│  User Input                                   Final Output  │
└─────────────────────────────────────────────────────────────┘
```

---

## 🚀 Features

- ✅ **Intelligent Topic Generation** — suggests trending, high-impact topics relevant to your field
- ✅ **Automated Deep Research** — gathers comprehensive background, methodologies, and data
- ✅ **Structured Paper Drafting** — generates IEEE/academic-style formatted research papers
- ✅ **AI Peer Review** — automatic quality assessment with actionable feedback
- ✅ **Full Pipeline Automation** — end-to-end with minimal user input required
- ✅ **Markdown Output** — clean, readable, and easy to convert to PDF or Word
- ✅ **Modular Agent Design** — each agent can be updated or replaced independently
- ✅ **Google ADK Integration** — leverages Google's Agent Development Kit for robust agent orchestration
- ✅ **Environment-based Config** — API keys managed securely via `.env` file

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| **Language** | Python 3.10+ |
| **AI Models** | Google Generative AI (Gemini) |
| **Agent Framework** | Google ADK (Agent Development Kit) |
| **Environment Management** | python-dotenv |
| **Output Format** | Markdown (.md), Plain Text (.txt) |
| **IDE** | Visual Studio Code |
| **Version Control** | Git & GitHub |

---

## 📁 Project Structure

```
Multi-agent-research-system/
│
├── 📂 agents/
│   ├── base_agent.py           # Abstract base class for all agents
│   ├── topic_suggester.py      # Topic Suggester Agent logic
│   ├── researcher.py           # Researcher Agent logic
│   ├── writer.py               # Writer Agent logic
│   └── reviewer.py             # Reviewer Agent logic
│
├── 📂 outputs/                 # Generated research papers & reviews
│   ├── *_draft.md              # Paper drafts
│   └── *_review.txt            # Review feedback files
│
├── 📂 utils/
│   └── helpers.py              # Utility/helper functions
│
├── main.py                     # 🚀 Main entry point — runs the full pipeline
├── requirements.txt            # All Python dependencies
├── .env                        # 🔑 API keys (NOT committed to GitHub)
├── .gitignore                  # Files to exclude from Git
└── README.md                   # Project documentation
```

---

## 📋 Prerequisites

Before you begin, make sure you have the following installed:

- ✅ [Python 3.10+](https://www.python.org/downloads/)
- ✅ [Git](https://git-scm.com/)
- ✅ A **Google Generative AI API Key** — get it from [Google AI Studio](https://aistudio.google.com/)
- ✅ [VS Code](https://code.visualstudio.com/) (recommended editor)

---

## ⚙️ Installation

### Step 1 — Clone the Repository

```bash
git clone https://github.com/AnjaliYadav-04/Multi-agent-research-system.git
cd Multi-agent-research-system
```

### Step 2 — Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate it (Windows CMD)
venv\Scripts\activate

# Activate it (Mac/Linux)
source venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 — Set Up Environment Variables

Create a `.env` file in the root of the project:

```bash
# Windows CMD
copy NUL .env

# Mac/Linux
touch .env
```

Open `.env` and add your API key:

```env
GOOGLE_API_KEY=your_google_api_key_here
```

> 🔒 **Never share or commit your `.env` file!** It is already listed in `.gitignore`.

---

## 🔧 Configuration

You can customize agent behaviour by editing the agent files inside `/agents/`:

| File | What to configure |
|---|---|
| `topic_suggester.py` | Number of topics suggested, focus areas |
| `researcher.py` | Research depth, number of sources |
| `writer.py` | Paper format (IEEE, APA, etc.), section structure |
| `reviewer.py` | Review criteria, scoring rubric |

---

## ▶️ How to Run

Make sure your virtual environment is active and `.env` is configured, then run:

```bash
python main.py
```

**You will be prompted to:**

```
Enter your area of interest: Artificial Intelligence in Healthcare

Suggested Topics:
  1. AI-based Early Detection of Alzheimer's Disease
  2. Deep Learning for Medical Image Segmentation
  3. NLP in Clinical Decision Support Systems
  ...

Select a topic (enter number): 2

🔍 Researcher Agent working...
✍️  Writer Agent drafting the paper...
🔎  Reviewer Agent reviewing...

✅ Done! Check the outputs/ folder for your files.
```

---

## 📄 Sample Output

**Draft Paper Structure (`*_draft.md`)**
```
# Deep Learning for Medical Image Segmentation

## Abstract
...

## 1. Introduction
...

## 2. Literature Review
...

## 3. Methodology
...

## 4. Results & Discussion
...

## 5. Conclusion
...

## References
...
```

**Review Feedback (`*_review.txt`)**
```
Overall Score: 8.2 / 10

Strengths:
- Well-structured introduction
- Clear methodology section

Suggestions:
- Add more recent citations (2022–2024)
- Expand the results section with quantitative metrics
- Improve the abstract clarity
```

---

## 📂 Output Files

| File | Description |
|---|---|
| `outputs/<topic>_draft.md` | Full research paper draft in Markdown format |
| `outputs/<topic>_review.txt` | AI peer review with scores and suggestions |

---

## 🐛 Troubleshooting

| Problem | Solution |
|---|---|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` again |
| `API Key Invalid` | Double-check your `.env` file and API key |
| `venv not recognized` | Use `python -m venv venv` instead |
| `Permission denied` on Windows | Run CMD as Administrator |
| Output files not generated | Check the `outputs/` folder or create it manually |

---

## 🤝 Contributing

Contributions are welcome! Here's how:

1. **Fork** the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Make your changes and commit: `git commit -m "Add your feature"`
4. Push to your fork: `git push origin feature/your-feature-name`
5. Open a **Pull Request**

---

## 👩‍💻 Author

<div align="center">

**Anjali Yadav**

🎓 AI & Multi-Agent Systems Enthusiast

[![GitHub](https://img.shields.io/badge/GitHub-AnjaliYadav--04-black?style=for-the-badge&logo=github)](https://github.com/AnjaliYadav-04)

</div>

---

## 📃 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

<div align="center">

⭐ **If you found this project helpful, please give it a star!** ⭐

</div>

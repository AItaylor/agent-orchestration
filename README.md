# Agent Orchestration Learning Project

Personal exploration of building and orchestrating AI agents using LangChain, xAI/Grok models, and Tavily search.

## Current Status (March 2026)
- Basic ReAct-style agent with Tavily weather search tool
- Conversation memory added
- Runs inside isolated virtual environment

## Prerequisites
- Windows 10/11
- Python 3.14.3 (installed globally from python.org)
- xAI API key (stored in `.env`)
- Tavily API key (stored in `.env`)

## Setup Instructions

1. Clone or navigate to the project folder:

```bash
cd C:\Users\micha\Dev\python-projects\agent-orchestration
text
```

2. Create and activate virtual environment (first time only):

```bash
python -m venv .venv
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.venv\Scripts\activate
```

3. Upgrade pip and install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Create `.env` file in the root with your keys:

```bash
XAI_API_KEY=your_xai_key_here
TAVILY_API_KEY=your_tavily_key_here
```

## Running the Agent
```bash
python first_agent.py
```

### Final Recommendation
Create and commit the initial README.md **today**, before moving to the next feature (e.g., interactive loop or new tools). Even a short, accurate version is far more valuable than a perfect one written months later.

Would you like guidance on initializing Git in this folder next, or would you prefer to proceed directly to implementing the interactive chat loop with memory?

# AI Agent Projects 🤖

Two AI projects built with **LangChain**, **Google Gemini**, and **Python**.

## 📁 Projects

### Project 1: AI Agent (`project-1-ai-agent/`)
A terminal-based general-purpose AI agent with:
- 🌐 Web search (DuckDuckGo)
- 🕐 Current time lookup (any IANA timezone)
- 💬 Conversation memory
- 🔧 Tool calling via LangChain

Run:
\`\`\`bash
python ai_agent_project.py
\`\`\`

### Project 2: Book Searcher (`project-2-book-searcher/`)
AI assistant that searches **Open Library API** for books.
- 📚 Real book search
- 🤖 Gemini decides when to use tools
- 🔗 LangChain tool binding

Run:
\`\`\`bash
python ai_searcher_project.py
\`\`\`

## 🛠️ Setup

1. Clone this repo:
\`\`\`bash
git clone https://github.com/YOUR_USERNAME/ai-agent-projects.git
cd ai-agent-projects
\`\`\`

2. Install dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

3. Create `.env` file and add your API key:
\`\`\`
GOOGLE_API_KEY=your_key_here
\`\`\`
Get a free key at: https://aistudio.google.com/apikey

4. Run either project!

## 📚 Learning Examples 
Python scripts demonstrating:
- JSON Schema validation
- Pydantic structured output
- Function calling (LangChain + Google GenAI)
- API integration basics

## ⚠️ Security Note
Never commit your `.env` file. It's already in `.gitignore`.
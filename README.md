# 🚀 Multi-Channel Content Machine (CrewAI)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![CrewAI](https://img.shields.io/badge/CrewAI-Agentic%20Framework-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![LLMs](https://img.shields.io/badge/LLMs-Gemini%20|%20OpenAI%20|%20Anthropic-brightgreen)

Welcome to the **Multi-Channel Content Machine**, an advanced Agentic AI application powered by **CrewAI**. This project orchestrates a team of autonomous AI agents to research a topic and generate a cohesive content strategy across multiple platforms (Blog, LinkedIn, and Twitter).

## ✨ Features

- **Multi-Agent Orchestration:** Utilizes `CrewAI` to manage specialized AI agents working sequentially.
- **Provider Flexibility:** Choose your preferred AI provider directly from the UI:
  - 🧠 Google Gemini (`gemini-2.5-flash`)
  - 🤖 OpenAI (`gpt-4o`)
  - 🚀 Anthropic (`claude-3-5-sonnet`)
- **Beautiful UI:** Built with `Streamlit` for a seamless and interactive user experience.
- **Secure API Management:** Supports `.env` for local API key storage, with an option to override or input keys dynamically via the sidebar.

## 🤖 Meet the Agents

The system is powered by three specialized AI agents:
1. **🔍 Trend Researcher:** Scours the internet for the latest trends, news, and key talking points about your inputted topic.
2. **📝 SEO Content Writer:** Takes the research data and crafts a highly engaging, SEO-optimized, long-form blog post.
3. **📱 Social Media Manager:** Repurposes the blog post into a viral LinkedIn story and a punchy Twitter thread.

## 🛠️ Installation

1. **Clone the repository** (or download the files).
2. **Navigate to the project directory:**
   ```bash
   cd "Multi-Channel-Content-Machine"
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Set up environment variables:**
   Create a `.env` file in the root directory and add your default API keys (Optional, you can also input them in the UI):
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

## 🚀 Usage

You can run the application using the provided batch script or via the terminal:

**Option 1: Using the Batch File (Windows)**
Double-click the `run.bat` file. This will automatically verify your dependencies and launch the Streamlit app.

**Option 2: Using the Terminal**
```bash
streamlit run app.py
```

Once the app opens in your browser:
1. Select your **AI Provider** from the sidebar.
2. Provide the corresponding **API Key** (if not already loaded from `.env`).
3. Enter a **Topic** in the main input field.
4. Click **Generate Content Strategy 🎯** and watch the agents collaborate in real-time!

## 📂 Project Structure

- `app.py`: The Streamlit frontend and UI logic.
- `crew_logic.py`: The core CrewAI logic containing Agent definitions, Tasks, and LLM configuration.
- `requirements.txt`: Python package dependencies.
- `run.bat`: Quick-start execution script for Windows.
- `.env`: Environment variables configuration.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

---
*Built as a portfolio showcase demonstrating Agentic AI engineering and Multi-Agent Orchestration.*

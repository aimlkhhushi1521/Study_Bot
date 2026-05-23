# 🤖 Personal AI Agent

A complete, production-ready Personal AI Agent built with Python, LangChain, and the ReAct framework. Features intelligent reasoning, memory, tool usage, and a modern chat interface.

## ✨ Features

- **ReAct Reasoning**: Step-by-step thinking with Thought → Action → Observation → Answer
- **Smart Memory**: Context-aware conversations that maintain history
- **Tool Usage**: 
  - Wikipedia search for general knowledge
  - Calculator for mathematical computations
- **Modern UI**: Clean, ChatGPT-like interface built with Streamlit
- **Multimodal Support**: Upload and analyze images with GPT-4 Vision
- **Customizable Settings**: Adjust temperature, clear chat, manage API keys
- **Error Handling**: Graceful error management with user-friendly messages

## 🧱 Tech Stack

- **Backend**: Python 3.13+
- **LLM Framework**: LangChain
- **LLM Provider**: OpenAI API (GPT-3.5-turbo, GPT-4 Vision)
- **Frontend/UI**: Streamlit
- **Memory**: ConversationBufferMemory
- **Tools**: Wikipedia API, NumExpr Calculator

## 📁 Project Structure

```
LLM_TA3_2026/
├── app.py              # Main Streamlit application
├── agent.py            # ReAct agent setup and configuration
├── tools.py            # Tool definitions (Wikipedia, calculator)
├── memory.py           # Memory management
├── utils.py            # Helper functions
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
└── .gitignore          # Git ignore file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Setup Environment

Create a `.env` file with your OpenAI API key:

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your API key
# OPENAI_API_KEY=your_actual_api_key_here
```

Get your API key from: https://platform.openai.com/api-keys

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at: **http://localhost:8501**

## 🎯 Usage Examples

### Text Queries
- "What is square root of 144?"
- "Explain machine learning in simple terms"
- "Who is the president of India?"
- "Calculate 25 * 48 + 100"
- "Search Wikipedia for quantum computing"

### Image Analysis
1. Click "Upload Image for Analysis"
2. Upload a JPG/PNG image
3. (Optional) Ask a specific question about the image
4. Click "Analyze Image"

## ⚙️ Configuration

### Sidebar Settings

- **API Key**: Enter your OpenAI API key (or use .env file)
- **Temperature**: Adjust creativity (0.0 = focused, 1.0 = creative)
- **Clear Chat**: Reset conversation history

## 🧠 How It Works

### ReAct Agent Flow

1. **User Input**: You ask a question
2. **Thought**: Agent reasons about what to do
3. **Action**: Selects appropriate tool (Wikipedia, Calculator, or none)
4. **Observation**: Tool returns result
5. **Repeat**: Steps 2-4 as needed
6. **Final Answer**: Agent provides comprehensive response

### Memory Management

- Conversations are stored in session state
- Context is maintained across multiple queries
- Clear chat button resets all memory

## 🔐 Security Notes

- Never commit your `.env` file to version control
- Keep your API key private
- The `.gitignore` file prevents accidental commits of sensitive data

## 🎨 Bonus Features

The codebase includes utilities for:
- **Text-to-Speech**: Convert responses to audio (requires `gtts` package)
- **Speech-to-Text**: Voice input using OpenAI Whisper API

To enable these, install additional packages:
```bash
pip install gtts SpeechRecognition
```

## 🐛 Troubleshooting

### Common Issues

**Error: OPENAI_API_KEY not found**
- Make sure you've created a `.env` file with your API key
- Or enter the API key in the sidebar

**ModuleNotFoundError**
- Run: `pip install -r requirements.txt`

**Streamlit not found**
- Install: `pip install streamlit`

## 📝 Requirements

See [requirements.txt](requirements.txt) for full list:
- langchain >= 0.3.0
- langchain-openai >= 0.2.0
- langchain-community >= 0.3.0
- streamlit >= 1.40.0
- python-dotenv >= 1.0.0
- wikipedia >= 1.4.0
- numexpr >= 2.8.0
- Pillow >= 10.0.0

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements!

---

Built with ❤️ using LangChain and Streamlit

# AI Marketing Agent

[![Python](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-0.1+-orange.svg)](https://langchain.com/)

AI-powered marketing agent with local LLM inference for campaign analysis, ad copy optimization, and market trend tracking.

## 🎯 Overview

Production-ready AI marketing agent built with FastAPI and LangChain. Features intelligent tool-calling architecture using Ollama Llama3 for private, cost-effective automation of marketing workflows.

**Key Features:**
- 🤖 Tool-calling agent with marketing-specific tools
- 📊 Campaign performance analysis and optimization
- ✍️ AI-powered ad copy optimization for different tones
- 📈 Market trend tracking and competitive intelligence
- 🔒 Local LLM inference (100% privacy, zero API costs)
- ⚡ FastAPI async architecture

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- Ollama installed and running (`ollama serve`)
- Llama3 model (`ollama pull llama3`)

### Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/ai-marketing-agent-robust.git
cd ai-marketing-agent-robust

# Install dependencies
pip install -r requirements.txt

# Start Ollama (separate terminal)
ollama serve
```

### Running

```bash
# Start API server
uvicorn app.main:app --reload --port 8000
```

API available at `http://localhost:8000`

### Usage Examples

```bash
# Campaign analysis
curl -X POST "http://localhost:8000/run-agent" \
  -H "Content-Type: application/json" \
  -d '{"task": "Analyze performance for SUMMER_SALE_2024"}'

# Copy optimization
curl -X POST "http://localhost:8000/run-agent" \
  -H "Content-Type: application/json" \
  -d '{"task": "Optimize \"Buy now!\" for professional tone"}'

# Market trends
curl -X POST "http://localhost:8000/run-agent" \
  -H "Content-Type: application/json" \
  -d '{"task": "Latest trends in e-commerce marketing?"}'
```

## 🏗️ Architecture

### Agent System

```
FastAPI Endpoint → LangChain Agent Executor → Tool-Calling Agent (Llama3) → Marketing Tools
```

### Marketing Tools

**📊 Performance Analysis**
- Campaign metrics (CTR, conversion rates)
- Input: `campaign_id`

**✍️ Copy Optimization**  
- Rewrite ad copy for different tones
- Supports: professional, casual, urgent, persuasive
- Input: `text`, `tone`

**📈 Market Trends**
- Industry benchmarks and competitive insights
- Input: `category`

## 🛠️ Tech Stack

- **Framework**: FastAPI
- **AI**: LangChain + Ollama Llama3
- **Agent Type**: Tool-Calling Agent
- **Python**: 3.9+

## 📊 API Reference

### POST `/run-agent`

Main agent interaction endpoint.

**Request:**
```json
{
  "task": "Your marketing query"
}
```

**Response:**
```json
{
  "status": "success", 
  "data": "Agent response with analysis"
}
```

## 🔧 Configuration

### Environment Variables

```bash
OLLAMA_MODEL=llama3
OLLAMA_BASE_URL=http://localhost:11434
API_HOST=0.0.0.0
API_PORT=8000
```

### Customization

Edit `app/services/agent.py` to modify:
- Model temperature
- System prompts
- Tool selection

## 🎓 Use Cases

### 1. Campaign Analysis
```python
response = agent_executor.invoke({
    "messages": [{
        "role": "user", 
        "content": "Analyze BLACK_FRIDAY_2024 performance"
    }]
})
```

### 2. Copy Optimization
```python
response = agent_executor.invoke({
    "messages": [{
        "role": "user", 
        "content": "Optimize 'Sale ends today!' for professional tone"
    }]
})
```

### 3. Market Intelligence
```python
response = agent_executor.invoke({
    "messages": [{
        "role": "user", 
        "content": "Trending strategies in fashion e-commerce?"
    }]
})
```

## 📁 Project Structure

```
ai-marketing-agent-robust/
├── app/
│   ├── main.py              # FastAPI application
│   ├── services/
│   │   ├── agent.py         # LangChain agent setup
│   │   └── tools/
│   │       └── marketing_tools.py  # Marketing tools
│   └── data/
│       └── campaign_metadata.json
├── requirements.txt
└── README.md
```

## 🔧 Adding New Tools

1. Create tool in `app/services/tools/marketing_tools.py`
2. Add to tools list in `app/services/agent.py`
3. Restart API server

```python
@tool
def new_tool(param: str):
    """Tool description."""
    # Your logic
    return "Result"
```

## 🚀 Deployment

### Docker

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Cloud Options

- **AWS**: ECS + EC2 (Ollama)
- **GCP**: Cloud Run + GCE (Ollama)  
- **Azure**: Container Instances + VM (Ollama)

## 📈 Performance

- ⚡ Response: 2-5 seconds per query
- 🧠 Model: Llama3 8B (local)
- 💾 Memory: ~8GB RAM for Ollama
- 🔒 Privacy: 100% local processing

## 🤝 Contributing

Areas for enhancement:
- Additional marketing tools
- Analytics dashboard
- Multi-language support
- Advanced reporting features

## 📄 License

MIT License - see [LICENSE](LICENSE) file

## 🙏 Acknowledgments

- [LangChain](https://langchain.com/) - Agent framework
- [Ollama](https://ollama.com/) - Local LLM inference
- [FastAPI](https://fastapi.tiangolo.com/) - Web framework
- [Meta Llama3](https://llama.meta.com/) - Language model

## 📞 Support

- Open GitHub issues for bugs/questions
- Check documentation in code comments
- Review tool implementations

---

**Perfect for learning LangChain agents and building production AI systems with intelligent automation.**
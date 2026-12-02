# AI Agent

Tool-using agent with calculator and search, exposed via FastAPI and Docker.

## Features

- Calculator tool for math expressions
- Search tool (mock knowledge base)
- FastAPI endpoint
- Docker support

## Quick Start

```bash
pip install -r requirements.txt
export HUGGINGFACEHUB_API_TOKEN=hf_...
uvicorn api:app --reload

## API Example
curl -X POST http://127.0.0.1:8000/agent \
  -H "Content-Type: application/json" \
  -d '{"question": "15 * 8"}'

## DOCKER
docker build -t ai-agent .
docker run -p 8000:8000 -e HUGGINGFACEHUB_API_TOKEN=hf_... ai-agent

## TOOLS

calculator | Evaluates math expressions
search | Looks up mock knowledge
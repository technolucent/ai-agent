# AI Agent

Simple tool-using agent with calculator and search.

## Tools
- Calculator — math expressions
- Search — mock knowledge lookup

## Run
```bash
pip install -r requirements.txt
export HUGGINGFACEHUB_API_TOKEN=hf_...
python agent.py

## API
```bash
uvicorn api:app --reload
curl -X POST http://127.0.0.1:8000/agent -H "Content-Type: application/json" -d '{"question": "15 * 8"}'

## Dockerfile
docker build -t ai-agent .
docker run -p 8000:8000 ai-agent
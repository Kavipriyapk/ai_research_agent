# AI Research Agent

An AI-powered Research Agent built using Python, Gemini, LangChain, and LangGraph. The agent can analyze user queries, perform web searches, retrieve information from Wikipedia, and generate intelligent responses.

## Features

- Answer research-based questions
- Internet search using DuckDuckGo
- Knowledge retrieval from Wikipedia
- AI-powered reasoning using Gemini
- Tool-calling agent architecture
- Environment variable support for secure API key management

## Technologies Used

- Python
- Google Gemini API
- LangChain
- LangGraph
- DuckDuckGo Search
- Wikipedia API
- Python Dotenv

## Project Architecture

                      User Query
                           │
                           ▼
                        Agent
                           │
             ┌─────────────┴─────────────┐
             ▼                           ▼
       Search Tool                 Wiki Tool
      (DuckDuckGo)                (Wikipedia)
             │                           │
             └─────────────┬─────────────┘
                           ▼
                 Information Retrieval
                           │
                           ▼
                      Gemini LLM
                           │
                           ▼
                    Reasoning & Summary
                           │
                           ▼
                      Final Answer

## Project Structure

```text
AI-Agent/
│
├── main.py
├── tools.py
├── .env
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### Clone Repository

```bash
git clone https://github.com/Kavipriyapk/ai_research_agent.git
cd ai_research_agent
```

### Create Virtual Environment

```bash
python -m venv agentenv
```

### Activate Environment

Windows:

```bash
agentenv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Setup API Key

Create a `.env` file and add:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

## Run Project

```bash
python main.py
```

## Example

Input:

```text
Applications of AI in Healthcare
```

Output:

```text
- Disease Diagnosis
- Drug Discovery
- Medical Imaging
- Personalized Medicine
- Patient Monitoring
```

## What I Learned

Through this project, I gained hands-on experience in:

- Large Language Models (LLMs)
- AI Agents
- Tool Calling
- Prompt Engineering
- LangChain Framework
- LangGraph ReAct Agents
- API Integration
- Environment Variable Management
- Git and GitHub

## Future Improvements

- Add Memory Support
- Integrate PDF-based RAG
- Add Vector Database (FAISS)
- Multi-Agent Architecture
- Real-time News APIs
- Healthcare-Specific Research Assistant

## Author

Kavipriya P

Aspiring AI/ML Engineer passionate about Generative AI, Machine Learning, Deep Learning, and AI Agents.

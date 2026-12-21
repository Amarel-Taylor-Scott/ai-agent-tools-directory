# 🤖 AI Agent Tools & Frameworks - API Directory

![Version](https://img.shields.io/badge/version-0.1.0-blue)
![Providers](https://img.shields.io/badge/providers-92-green)
![Free](https://img.shields.io/badge/free_tools-56-brightgreen)
![Categories](https://img.shields.io/badge/categories-18-purple)

> **The most comprehensive directory of AI agent tools, frameworks, and APIs.**
> Scan endpoints, check installed packages, and discover the best tools for building AI agents.

<details><summary><strong>Table of Contents</strong></summary>

- [Why This Exists](#why-this-exists)
- [Quick Start](#quick-start)
- [Provider Overview](#provider-overview)
- [Truly Free / Open Source](#truly-free--open-source)
- [Generous Free Tier](#generous-free-tier)
- [Free Credits on Signup](#free-credits-on-signup)
- [Freemium](#freemium)
- [Pay-per-Use](#pay-per-use)
- [Routers / Aggregators](#routers--aggregators)
- [Local / Self-Hosted](#local--self-hosted)
- [Categories](#categories)
- [Status Legend](#status-legend)
- [Project Structure](#project-structure)
- [Setup](#setup)
- [CLI Reference](#cli-reference)
- [Sister Projects](#sister-projects)
- [Related Open-Core & Hosted Ecosystem](#related-open-core--hosted-ecosystem)
- [License](#license)

</details>

## Why This Exists

Building AI agents requires stitching together **dozens of tools** - LLM providers, vector databases,
search APIs, browser automation, memory layers, and more. This directory:

- **Catalogues 80+ tools** across 19 categories with accurate free-tier info
- **Scans endpoints** and checks installed packages so you know what's working
- **Exports data** in JSON/CSV/YAML/HTML for integration into your own projects
- **Provides a CLI** to quickly check dependencies and explore the ecosystem

## Quick Start

```bash
# Clone and install
git clone https://github.com/Amarel-Taylor-Scott/ai-agent-tools-directory.git
cd ai-agent-tools-directory
pip install -r requirements.txt

# List all providers
python main.py list

# Check which packages you have installed
python main.py check-deps

# Scan all endpoints (set API keys in .env first)
cp .env.example .env
python main.py scan

# Export provider data
python main.py export --format json
```

### Minimal Agent Example (Python)

```python
from openai import OpenAI

client = OpenAI()  # uses OPENAI_API_KEY

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "What agent frameworks exist?"}],
    tools=[{
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the web for information",
            "parameters": {
                "type": "object",
                "properties": {"query": {"type": "string"}},
                "required": ["query"],
            },
        },
    }],
)
print(response.choices[0].message)
```

## Provider Overview

| # | Provider | Category | Tier | Free Limits |
|--:|----------|----------|------|-------------|
| 1 | [LangChain](https://python.langchain.com) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 2 | [LlamaIndex](https://www.llamaindex.ai) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 3 | [CrewAI](https://www.crewai.com) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 4 | [Haystack](https://haystack.deepset.ai) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 5 | [Semantic Kernel](https://learn.microsoft.com/semantic-kernel) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 6 | [Phidata](https://docs.phidata.com) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 7 | [Smolagents](https://huggingface.co/docs/smolagents) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 8 | [PydanticAI](https://ai.pydantic.dev) | Agent Frameworks | Truly Free / Open Source | Unlimited (OSS) |
| 9 | [AutoGen](https://microsoft.github.io/autogen) | Multi-Agent Systems | Truly Free / Open Source | Unlimited (OSS) |
| 10 | [MetaGPT](https://docs.deepwisdom.ai) | Multi-Agent Systems | Truly Free / Open Source | Unlimited (OSS) |
| 11 | [CAMEL](https://www.camel-ai.org) | Multi-Agent Systems | Truly Free / Open Source | Unlimited (OSS) |
| 12 | [LangGraph](https://langchain-ai.github.io/langgraph) | Orchestration | Truly Free / Open Source | Unlimited (OSS) |
| 13 | [Prefect](https://www.prefect.io) | Orchestration | Truly Free / Open Source | Unlimited (OSS) |
| 14 | [Temporal](https://temporal.io) | Orchestration | Truly Free / Open Source | Unlimited (OSS) |
| 15 | [Playwright](https://playwright.dev) | Browser Automation | Truly Free / Open Source | Unlimited (OSS) |
| 16 | [Selenium](https://www.selenium.dev) | Browser Automation | Truly Free / Open Source | Unlimited (OSS) |
| 17 | [Browser Use](https://browser-use.com) | Browser Automation | Truly Free / Open Source | Unlimited (OSS) |
| 18 | [Teleion Labs Computer-Use Org Brain Onboarding](https://teleionlabs.com/computer-use) | Browser Automation | Truly Free / Open Source | Free Zero-API Computer-Use onboarding & pre-click 70% confidence co-pilot |
| 19 | UI-TARS Desktop | Browser Automation | Truly Free / Open Source | Unlimited (Apache-2.0 OSS) |
| 20 | Cua | Browser Automation | Truly Free / Open Source | Unlimited (MIT OSS) |
| 21 | OmniParser | Browser Automation | Truly Free / Open Source | Unlimited (CC-BY-4.0) |
| 22 | Agent S | Browser Automation | Truly Free / Open Source | Unlimited (Apache-2.0 OSS) |
| 23 | Page Agent | Browser Automation | Truly Free / Open Source | Unlimited (MIT OSS) |
| 24 | Windows-MCP | Browser Automation | Truly Free / Open Source | Unlimited (MIT OSS) |
| 25 | [Screenpipe](https://screenpi.pe) | Browser Automation | Truly Free / Open Source | Local source-available desktop screen/audio capture |
| 26 | [Crawl4AI](https://crawl4ai.com) | Web Scraping | Truly Free / Open Source | Unlimited (OSS) |
| 27 | [ChromaDB](https://www.trychroma.com) | Vector Databases | Truly Free / Open Source | Unlimited (OSS) |
| 28 | [FAISS](https://faiss.ai) | Vector Databases | Truly Free / Open Source | Unlimited (OSS) |
| 29 | [Milvus](https://milvus.io) | Vector Databases | Truly Free / Open Source | Unlimited (OSS) |
| 30 | [Qdrant](https://qdrant.tech) | Vector Databases | Truly Free / Open Source | Unlimited (OSS) |
| 31 | [pgvector](https://github.com/pgvector/pgvector) | Vector Databases | Truly Free / Open Source | Unlimited (OSS, needs Postgres) |
| 32 | [Mem0](https://mem0.ai) | Memory & State | Truly Free / Open Source | Unlimited (OSS) |
| 33 | [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) | Memory & State | Truly Free / Open Source | Unlimited (MIT, pure-stdlib OSS) |
| 34 | [Langfuse](https://langfuse.com) | Observability & Tracing | Truly Free / Open Source | Unlimited (self-hosted) |
| 35 | [Arize Phoenix](https://phoenix.arize.com) | Observability & Tracing | Truly Free / Open Source | Unlimited (OSS) |
| 36 | [LiteLLM](https://litellm.ai) | AI Gateways & Routers | Truly Free / Open Source | Unlimited (OSS) |
| 37 | [MCP SDK](https://modelcontextprotocol.io) | Model Context Protocol | Truly Free / Open Source | Unlimited (OSS) |
| 38 | [n8n](https://n8n.io) | Workflow Automation | Truly Free / Open Source | Unlimited (self-hosted) |
| 39 | [Dify](https://dify.ai) | Workflow Automation | Truly Free / Open Source | Unlimited (self-hosted) |
| 40 | [Flowise](https://flowiseai.com) | Workflow Automation | Truly Free / Open Source | Unlimited (self-hosted) |
| 41 | [LangSmith](https://smith.langchain.com) | Observability & Tracing | Generous Free Tier | 5k traces/mo |
| 42 | [Tavily](https://tavily.com) | Search APIs | Generous Free Tier | 1,000 searches/mo |
| 43 | [Serper](https://serper.dev) | Search APIs | Generous Free Tier | 2,500 searches free |
| 44 | [Brave Search API](https://brave.com/search/api) | Search APIs | Generous Free Tier | 2,000 queries/mo |
| 45 | [Exa](https://exa.ai) | Search APIs | Generous Free Tier | 1,000 searches/mo |
| 46 | [Browserbase](https://www.browserbase.com) | Browser Automation | Generous Free Tier | Free tier available |
| 47 | [Pinecone](https://www.pinecone.io) | Vector Databases | Generous Free Tier | Free starter plan (1 index) |
| 48 | [Weaviate Cloud](https://weaviate.io) | Vector Databases | Generous Free Tier | Free sandbox cluster |
| 49 | [Composio](https://composio.dev) | Tool Platforms | Generous Free Tier | Free tier (100+ tool integrations) |
| 50 | [Toolhouse](https://toolhouse.ai) | Tool Platforms | Generous Free Tier | Free tier available |
| 51 | [E2B](https://e2b.dev) | Code Sandboxes | Generous Free Tier | 100 sandbox hrs/mo |
| 52 | [Helicone](https://helicone.ai) | Observability & Tracing | Generous Free Tier | 100k requests/mo |
| 53 | [Jina Reader](https://jina.ai/reader) | Web Scraping | Generous Free Tier | Free (rate-limited) |
| 54 | [AgentOps](https://agentops.ai) | Agent-as-a-Service | Generous Free Tier | Free tier (1k events/day) |
| 55 | [Zep Cloud](https://www.getzep.com) | Memory & State | Generous Free Tier | Free tier available |
| 56 | [OpenAI](https://platform.openai.com) | LLM Providers | Free Credits on Signup | $5-$18 free credits |
| 57 | [Anthropic](https://console.anthropic.com) | LLM Providers | Free Credits on Signup | $5 free credits |
| 58 | [Google Gemini](https://aistudio.google.com) | LLM Providers | Free Credits on Signup | Free tier (15 RPM) |
| 59 | [Groq](https://console.groq.com) | LLM Providers | Free Credits on Signup | Free tier (30 RPM) |
| 60 | [Together AI](https://api.together.xyz) | LLM Providers | Free Credits on Signup | $5 free credits |
| 61 | [Fireworks AI](https://fireworks.ai) | LLM Providers | Free Credits on Signup | $1 free credits |
| 62 | [Cohere](https://dashboard.cohere.com) | LLM Providers | Free Credits on Signup | Trial API keys (rate-limited) |
| 63 | [Mistral](https://console.mistral.ai) | LLM Providers | Free Credits on Signup | Free tier available |
| 64 | [DeepSeek](https://platform.deepseek.com) | LLM Providers | Free Credits on Signup | Free credits on signup |
| 65 | [Cerebras](https://cloud.cerebras.ai) | LLM Providers | Free Credits on Signup | Free tier (30 RPM) |
| 66 | [Firecrawl](https://firecrawl.dev) | Web Scraping | Free Credits on Signup | 500 pages free |
| 67 | [SerpAPI](https://serpapi.com) | Search APIs | Free Credits on Signup | 100 searches/mo |
| 68 | [Dify Cloud](https://cloud.dify.ai) | Workflow Automation | Freemium | 200 msg credits on signup |
| 69 | [n8n Cloud](https://n8n.io/cloud) | Workflow Automation | Freemium | Free starter plan |
| 70 | [Zapier AI Actions](https://zapier.com) | Workflow Automation | Freemium | Free tier (limited actions) |
| 71 | [Relevance AI](https://relevanceai.com) | Agent-as-a-Service | Freemium | Free tier (100 credits/day) |
| 72 | [Apify](https://apify.com) | Web Scraping | Freemium | $5 free credits/mo |
| 73 | [ElevenLabs](https://elevenlabs.io) | Voice Agents | Freemium | 10k chars/mo free |
| 74 | [Retell AI](https://www.retellai.com) | Voice Agents | Freemium | $10 free credits |
| 75 | [Teleion Labs Multi-Silo Analog Org Brain](https://app.teleionlabs.com/start) | Memory & State | Truly Free / Open Source | Free remote OAuth 2.1 Vector + Graph MCP Org Brain & 0-100 Analog Grader |
| 76 | [Modal](https://modal.com) | Compute Platforms | Pay-per-Use | $30 free/mo compute |
| 77 | [Replicate](https://replicate.com) | Compute Platforms | Pay-per-Use | Pay-per-use |
| 78 | [RunPod](https://www.runpod.io) | Compute Platforms | Pay-per-Use | Pay-per-use (GPU) |
| 79 | [Lambda](https://lambdalabs.com) | Compute Platforms | Pay-per-Use | Pay-per-use (GPU) |
| 80 | [Vapi](https://vapi.ai) | Voice Agents | Pay-per-Use | Pay-per-minute |
| 81 | [LiveKit](https://livekit.io) | Voice Agents | Pay-per-Use | Pay-per-use |
| 82 | [Scale AI](https://scale.com) | Agent-as-a-Service | Pay-per-Use | Pay-per-use |
| 83 | [OpenRouter](https://openrouter.ai) | AI Gateways & Routers | Routers / Aggregators | Free models available |
| 84 | [Portkey](https://portkey.ai) | AI Gateways & Routers | Routers / Aggregators | 10k requests/mo free |
| 85 | [Ollama](https://ollama.com) | LLM Providers | Local / Self-Hosted | Unlimited (local) |
| 86 | [vLLM](https://docs.vllm.ai) | LLM Providers | Local / Self-Hosted | Unlimited (local, needs GPU) |
| 87 | [LocalAI](https://localai.io) | LLM Providers | Local / Self-Hosted | Unlimited (local) |
| 88 | [LM Studio](https://lmstudio.ai) | LLM Providers | Local / Self-Hosted | Unlimited (local) |
| 89 | [Jan](https://jan.ai) | LLM Providers | Local / Self-Hosted | Unlimited (local) |
| 90 | [GPT4All](https://gpt4all.io) | LLM Providers | Local / Self-Hosted | Unlimited (local) |
| 91 | [SearXNG](https://docs.searxng.org) | Search APIs | Local / Self-Hosted | Unlimited (self-hosted) |
| 92 | [text-generation-webui](https://github.com/oobabooga/text-generation-webui) | LLM Providers | Local / Self-Hosted | Unlimited (local, needs GPU) |

## Truly Free / Open Source

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [LangChain](https://python.langchain.com) | Agent Frameworks | - | Unlimited (OSS) | `pip install langchain` | agents, tool_calling, rag, memory |
| [LlamaIndex](https://www.llamaindex.ai) | Agent Frameworks | - | Unlimited (OSS) | `pip install llama-index` | agents, rag, tool_calling, streaming |
| [CrewAI](https://www.crewai.com) | Agent Frameworks | - | Unlimited (OSS) | `pip install crewai` | agents, multi_agent, tool_calling, rag |
| [Haystack](https://haystack.deepset.ai) | Agent Frameworks | - | Unlimited (OSS) | `pip install haystack-ai` | agents, rag, tool_calling, streaming |
| [Semantic Kernel](https://learn.microsoft.com/semantic-kernel) | Agent Frameworks | - | Unlimited (OSS) | `pip install semantic-kernel` | agents, tool_calling, memory, streaming |
| [Phidata](https://docs.phidata.com) | Agent Frameworks | - | Unlimited (OSS) | `pip install phidata` | agents, tool_calling, rag, memory |
| [Smolagents](https://huggingface.co/docs/smolagents) | Agent Frameworks | - | Unlimited (OSS) | `pip install smolagents` | agents, tool_calling, code_exec |
| [PydanticAI](https://ai.pydantic.dev) | Agent Frameworks | - | Unlimited (OSS) | `pip install pydantic-ai` | agents, tool_calling, streaming, type_safe |
| [AutoGen](https://microsoft.github.io/autogen) | Multi-Agent Systems | - | Unlimited (OSS) | `pip install autogen-agentchat` | multi_agent, tool_calling, code_exec, streaming |
| [MetaGPT](https://docs.deepwisdom.ai) | Multi-Agent Systems | - | Unlimited (OSS) | `pip install metagpt` | multi_agent, code_exec, agents |
| [CAMEL](https://www.camel-ai.org) | Multi-Agent Systems | - | Unlimited (OSS) | `pip install camel-ai` | multi_agent, tool_calling, rag |
| [LangGraph](https://langchain-ai.github.io/langgraph) | Orchestration | - | Unlimited (OSS) | `pip install langgraph` | orchestration, agents, streaming, tool_calling |
| [Prefect](https://www.prefect.io) | Orchestration | - | Unlimited (OSS) | `pip install prefect` | orchestration, scheduling, monitoring |
| [Temporal](https://temporal.io) | Orchestration | - | Unlimited (OSS) | `pip install temporalio` | orchestration, scheduling, streaming |
| [Playwright](https://playwright.dev) | Browser Automation | - | Unlimited (OSS) | `pip install playwright` | browser, scraping, testing |
| [Selenium](https://www.selenium.dev) | Browser Automation | - | Unlimited (OSS) | `pip install selenium` | browser, scraping, testing |
| [Browser Use](https://browser-use.com) | Browser Automation | - | Unlimited (OSS) | `pip install browser-use` | browser, agents, vision |
| [Teleion Labs Computer-Use Org Brain Onboarding](https://teleionlabs.com/computer-use) | Browser Automation | `https://app.teleionlabs.com/api/v1/computer-use/screen-ingest` | Free Zero-API Computer-Use onboarding & pre-click 70% confidence co-pilot | - | browser, computer_use, memory, agents |
| UI-TARS Desktop | Browser Automation | - | Unlimited (Apache-2.0 OSS) | - | computer_use, browser, agents |
| Cua | Browser Automation | - | Unlimited (MIT OSS) | `pip install cua-agent` | computer_use, agents |
| OmniParser | Browser Automation | - | Unlimited (CC-BY-4.0) | - | computer_use, vision |
| Agent S | Browser Automation | - | Unlimited (Apache-2.0 OSS) | `pip install gui-agents` | computer_use, agents |
| Page Agent | Browser Automation | - | Unlimited (MIT OSS) | - | browser, computer_use, agents |
| Windows-MCP | Browser Automation | - | Unlimited (MIT OSS) | - | computer_use, agents |
| [Screenpipe](https://screenpi.pe) | Browser Automation | - | Local source-available desktop screen/audio capture | - | computer_use, memory |
| [Crawl4AI](https://crawl4ai.com) | Web Scraping | - | Unlimited (OSS) | `pip install crawl4ai` | scraping, markdown |
| [ChromaDB](https://www.trychroma.com) | Vector Databases | - | Unlimited (OSS) | `pip install chromadb` | vector_store, embedding |
| [FAISS](https://faiss.ai) | Vector Databases | - | Unlimited (OSS) | `pip install faiss-cpu` | vector_store |
| [Milvus](https://milvus.io) | Vector Databases | - | Unlimited (OSS) | `pip install pymilvus` | vector_store, embedding, streaming |
| [Qdrant](https://qdrant.tech) | Vector Databases | - | Unlimited (OSS) | `pip install qdrant-client` | vector_store, embedding |
| [pgvector](https://github.com/pgvector/pgvector) | Vector Databases | - | Unlimited (OSS, needs Postgres) | `pip install pgvector` | vector_store |
| [Mem0](https://mem0.ai) | Memory & State | - | Unlimited (OSS) | `pip install mem0ai` | memory, agents |
| [org-brain-generator](https://github.com/Amarel-Taylor-Scott/org-brain-generator) | Memory & State | - | Unlimited (MIT, pure-stdlib OSS) | `org-brain-generator serve-mcp --transport stdio` | memory, agents, tool_calling, rag |
| [Langfuse](https://langfuse.com) | Observability & Tracing | - | Unlimited (self-hosted) | `pip install langfuse` | observability, tracing, evaluation |
| [Arize Phoenix](https://phoenix.arize.com) | Observability & Tracing | - | Unlimited (OSS) | `pip install arize-phoenix` | observability, tracing, evaluation |
| [LiteLLM](https://litellm.ai) | AI Gateways & Routers | - | Unlimited (OSS) | `pip install litellm` | streaming, tool_calling, embedding |
| [MCP SDK](https://modelcontextprotocol.io) | Model Context Protocol | - | Unlimited (OSS) | `pip install mcp` | tool_calling, agents |
| [n8n](https://n8n.io) | Workflow Automation | - | Unlimited (self-hosted) | `npx n8n` | orchestration, agents, tool_calling |
| [Dify](https://dify.ai) | Workflow Automation | - | Unlimited (self-hosted) | - | agents, rag, orchestration, tool_calling |
| [Flowise](https://flowiseai.com) | Workflow Automation | - | Unlimited (self-hosted) | `npx flowise start` | agents, rag, orchestration |
| [Teleion Labs Multi-Silo Analog Org Brain](https://app.teleionlabs.com/start) | Memory & State | `https://app.teleionlabs.com/mcp/v1` | Free remote OAuth 2.1 Vector + Graph MCP Org Brain & 0-100 Analog Grader | - | memory, agents, tool_calling, evaluation |

## Generous Free Tier

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [LangSmith](https://smith.langchain.com) | Observability & Tracing | `https://api.smith.langchain.com` | 5k traces/mo | `pip install langsmith` | observability, tracing, evaluation |
| [Tavily](https://tavily.com) | Search APIs | `https://api.tavily.com` | 1,000 searches/mo | `pip install tavily-python` | search |
| [Serper](https://serper.dev) | Search APIs | `https://google.serper.dev` | 2,500 searches free | - | search |
| [Brave Search API](https://brave.com/search/api) | Search APIs | `https://api.search.brave.com/res/v1` | 2,000 queries/mo | - | search |
| [Exa](https://exa.ai) | Search APIs | `https://api.exa.ai` | 1,000 searches/mo | `pip install exa-py` | search, embedding |
| [Browserbase](https://www.browserbase.com) | Browser Automation | `https://api.browserbase.com` | Free tier available | `pip install browserbase` | browser, scraping |
| [Pinecone](https://www.pinecone.io) | Vector Databases | `https://api.pinecone.io` | Free starter plan (1 index) | `pip install pinecone` | vector_store, embedding |
| [Weaviate Cloud](https://weaviate.io) | Vector Databases | `https://console.weaviate.cloud` | Free sandbox cluster | `pip install weaviate-client` | vector_store, embedding |
| [Composio](https://composio.dev) | Tool Platforms | `https://backend.composio.dev/api` | Free tier (100+ tool integrations) | `pip install composio-core` | tool_calling, agents |
| [Toolhouse](https://toolhouse.ai) | Tool Platforms | `https://api.toolhouse.ai` | Free tier available | `pip install toolhouse` | tool_calling, agents |
| [E2B](https://e2b.dev) | Code Sandboxes | `https://api.e2b.dev` | 100 sandbox hrs/mo | `pip install e2b-code-interpreter` | code_exec, agents |
| [Helicone](https://helicone.ai) | Observability & Tracing | `https://api.helicone.ai` | 100k requests/mo | - | observability, tracing |
| [Jina Reader](https://jina.ai/reader) | Web Scraping | `https://r.jina.ai` | Free (rate-limited) | - | scraping, markdown |
| [AgentOps](https://agentops.ai) | Agent-as-a-Service | `https://api.agentops.ai` | Free tier (1k events/day) | `pip install agentops` | observability, agents |
| [Zep Cloud](https://www.getzep.com) | Memory & State | `https://api.getzep.com` | Free tier available | `pip install zep-python` | memory, agents, rag |

## Free Credits on Signup

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [OpenAI](https://platform.openai.com) | LLM Providers | `https://api.openai.com/v1` | $5-$18 free credits | `pip install openai` | tool_calling, streaming, vision, embedding |
| [Anthropic](https://console.anthropic.com) | LLM Providers | `https://api.anthropic.com/v1` | $5 free credits | `pip install anthropic` | tool_calling, streaming, vision, agents |
| [Google Gemini](https://aistudio.google.com) | LLM Providers | `https://generativelanguage.googleapis.com/v1beta` | Free tier (15 RPM) | `pip install google-generativeai` | tool_calling, streaming, vision, embedding |
| [Groq](https://console.groq.com) | LLM Providers | `https://api.groq.com/openai/v1` | Free tier (30 RPM) | `pip install groq` | tool_calling, streaming |
| [Together AI](https://api.together.xyz) | LLM Providers | `https://api.together.xyz/v1` | $5 free credits | `pip install together` | tool_calling, streaming, embedding |
| [Fireworks AI](https://fireworks.ai) | LLM Providers | `https://api.fireworks.ai/inference/v1` | $1 free credits | `pip install fireworks-ai` | tool_calling, streaming, embedding |
| [Cohere](https://dashboard.cohere.com) | LLM Providers | `https://api.cohere.com/v2` | Trial API keys (rate-limited) | `pip install cohere` | tool_calling, streaming, rag, embedding |
| [Mistral](https://console.mistral.ai) | LLM Providers | `https://api.mistral.ai/v1` | Free tier available | `pip install mistralai` | tool_calling, streaming, embedding |
| [DeepSeek](https://platform.deepseek.com) | LLM Providers | `https://api.deepseek.com/v1` | Free credits on signup | - | tool_calling, streaming |
| [Cerebras](https://cloud.cerebras.ai) | LLM Providers | `https://api.cerebras.ai/v1` | Free tier (30 RPM) | `pip install cerebras-cloud-sdk` | tool_calling, streaming |
| [Firecrawl](https://firecrawl.dev) | Web Scraping | `https://api.firecrawl.dev/v1` | 500 pages free | `pip install firecrawl-py` | scraping, markdown |
| [SerpAPI](https://serpapi.com) | Search APIs | `https://serpapi.com` | 100 searches/mo | `pip install google-search-results` | search |

## Freemium

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [Dify Cloud](https://cloud.dify.ai) | Workflow Automation | `https://api.dify.ai/v1` | 200 msg credits on signup | - | agents, rag, orchestration, tool_calling |
| [n8n Cloud](https://n8n.io/cloud) | Workflow Automation | - | Free starter plan | - | orchestration, agents, tool_calling |
| [Zapier AI Actions](https://zapier.com) | Workflow Automation | `https://actions.zapier.com` | Free tier (limited actions) | - | tool_calling, orchestration |
| [Relevance AI](https://relevanceai.com) | Agent-as-a-Service | `https://api-bcbe5a.stack.tryrelevance.com` | Free tier (100 credits/day) | - | agents, tool_calling, rag |
| [Apify](https://apify.com) | Web Scraping | `https://api.apify.com/v2` | $5 free credits/mo | `pip install apify-client` | scraping, browser |
| [ElevenLabs](https://elevenlabs.io) | Voice Agents | `https://api.elevenlabs.io/v1` | 10k chars/mo free | `pip install elevenlabs` | voice, streaming |
| [Retell AI](https://www.retellai.com) | Voice Agents | `https://api.retellai.com` | $10 free credits | - | voice, agents, streaming |

## Pay-per-Use

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [Modal](https://modal.com) | Compute Platforms | `https://api.modal.com` | $30 free/mo compute | `pip install modal` | code_exec, compute |
| [Replicate](https://replicate.com) | Compute Platforms | `https://api.replicate.com/v1` | Pay-per-use | `pip install replicate` | compute, streaming |
| [RunPod](https://www.runpod.io) | Compute Platforms | `https://api.runpod.ai/v2` | Pay-per-use (GPU) | `pip install runpod` | compute |
| [Lambda](https://lambdalabs.com) | Compute Platforms | `https://cloud.lambdalabs.com/api/v1` | Pay-per-use (GPU) | - | compute |
| [Vapi](https://vapi.ai) | Voice Agents | `https://api.vapi.ai` | Pay-per-minute | - | voice, agents, tool_calling, streaming |
| [LiveKit](https://livekit.io) | Voice Agents | - | Pay-per-use | `pip install livekit` | voice, agents, streaming |
| [Scale AI](https://scale.com) | Agent-as-a-Service | `https://api.scale.com/v1` | Pay-per-use | - | evaluation, agents |

## Routers / Aggregators

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [OpenRouter](https://openrouter.ai) | AI Gateways & Routers | `https://openrouter.ai/api/v1` | Free models available | - | tool_calling, streaming |
| [Portkey](https://portkey.ai) | AI Gateways & Routers | `https://api.portkey.ai/v1` | 10k requests/mo free | `pip install portkey-ai` | tool_calling, streaming, observability |

## Local / Self-Hosted

| Provider | Category | Endpoint | Free Limits | Install | Features |
| --- | --- | --- | --- | --- | --- |
| [Ollama](https://ollama.com) | LLM Providers | `http://localhost:11434` | Unlimited (local) | - | tool_calling, streaming, embedding |
| [vLLM](https://docs.vllm.ai) | LLM Providers | `http://localhost:8000` | Unlimited (local, needs GPU) | `pip install vllm` | tool_calling, streaming |
| [LocalAI](https://localai.io) | LLM Providers | `http://localhost:8080` | Unlimited (local) | - | tool_calling, streaming, embedding, voice |
| [LM Studio](https://lmstudio.ai) | LLM Providers | `http://localhost:1234` | Unlimited (local) | - | streaming, embedding |
| [Jan](https://jan.ai) | LLM Providers | `http://localhost:1337` | Unlimited (local) | - | streaming |
| [GPT4All](https://gpt4all.io) | LLM Providers | `http://localhost:4891` | Unlimited (local) | `pip install gpt4all` | streaming, embedding |
| [SearXNG](https://docs.searxng.org) | Search APIs | `http://localhost:8888` | Unlimited (self-hosted) | - | search |
| [text-generation-webui](https://github.com/oobabooga/text-generation-webui) | LLM Providers | `http://localhost:5000` | Unlimited (local, needs GPU) | - | streaming |

## Categories

| Category | Count | Examples |
|----------|------:|----------|
| Agent Frameworks | 8 | LangChain, LlamaIndex, CrewAI +5 more |
| Multi-Agent Systems | 3 | AutoGen, MetaGPT, CAMEL |
| Orchestration | 3 | LangGraph, Prefect, Temporal |
| Tool Platforms | 2 | Composio, Toolhouse |
| Model Context Protocol | 1 | MCP SDK |
| Code Sandboxes | 1 | E2B |
| Browser Automation | 12 | Playwright, Selenium, Browser Use +9 more |
| Search APIs | 6 | Tavily, Serper, Brave Search API +3 more |
| Web Scraping | 4 | Crawl4AI, Jina Reader, Firecrawl +1 more |
| Memory & State | 4 | Mem0, org-brain-generator, Zep Cloud +1 more |
| Vector Databases | 7 | ChromaDB, FAISS, Milvus +4 more |
| Observability & Tracing | 4 | Langfuse, Arize Phoenix, LangSmith +1 more |
| AI Gateways & Routers | 3 | LiteLLM, OpenRouter, Portkey |
| Workflow Automation | 6 | n8n, Dify, Flowise +3 more |
| Voice Agents | 4 | ElevenLabs, Retell AI, Vapi +1 more |
| LLM Providers | 17 | OpenAI, Anthropic, Google Gemini +14 more |
| Compute Platforms | 4 | Modal, Replicate, RunPod +1 more |
| Agent-as-a-Service | 3 | AgentOps, Relevance AI, Scale AI |

## Status Legend

| Emoji | Status | Meaning |
|:-----:|--------|---------|
| ✅ | `working` | API responded successfully |
| 🟡 | `reachable` | Endpoint reachable but returned non-200 |
| 📦 | `installed` | Python package is installed locally |
| ➖ | `not_installed` | Python package not found |
| 🔑 | `auth_missing` | API key not configured in .env |
| 🚫 | `auth_failed` | API key rejected (401/403) |
| 💳 | `needs_credits` | Account needs credits/payment |
| ⏳ | `rate_limited` | Hit rate limit (429) |
| ⏰ | `timeout` | Request timed out |
| ❌ | `error` | Server error (5xx) |
| ⚫ | `offline` | Connection refused / unreachable |
| ❓ | `unknown` | Not yet scanned |

## Project Structure

```
ai-agent-tools-directory/
├── main.py                 # CLI entry point
├── providers.py            # Provider registry (80+ tools)
├── scanner.py              # Async endpoint & package scanner
├── report_generator.py     # README auto-generator
├── config.py               # Configuration loader
├── config.yaml             # Scan & report settings
├── requirements.txt        # Python dependencies
├── .env.example            # API key template
├── data/
│   └── last_scan.json      # Most recent scan results
├── .github/
│   ├── pull_request_template.md
│   └── ISSUE_TEMPLATE/
│       ├── bug-report.md
│       ├── new-provider.md
│       └── provider-update.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── LICENSE
```

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Copy and configure API keys
cp .env.example .env
# Edit .env with your keys (only needed for providers you want to test)

# 3. Run your first scan
python main.py scan

# 4. Check installed packages
python main.py check-deps
```

Most **Tier 1 (OSS)** tools need no API keys - just `pip install` them.
For cloud APIs, sign up at each provider and add keys to `.env`.

## CLI Reference

| Command | Description |
|---------|-------------|
| `python main.py scan` | Scan endpoints and installed packages |
| `python main.py scan --tier free` | Scan only free/OSS providers |
| `python main.py scan --category vector_db` | Scan only vector databases |
| `python main.py scan --provider Ollama` | Scan a single provider |
| `python main.py scan --report` | Scan and regenerate README |
| `python main.py list` | List all providers in a table |
| `python main.py list --format json` | List as JSON |
| `python main.py list --category llm_provider` | List only LLM providers |
| `python main.py check-deps` | Check which packages are installed |
| `python main.py categories` | Show all categories with counts |
| `python main.py export --format json` | Export to JSON |
| `python main.py export --format csv` | Export to CSV |
| `python main.py export --format html` | Export to HTML |
| `python main.py report` | Regenerate README.md |
| `python main.py version` | Print version |

## Sister Projects

| Project | Description |
|---------|-------------|
| [🎨 AI Image Generation API Directory](https://github.com/TaylorAmarelTech/ai-image-generation-api-endpoints-directory) | 40+ image generation API endpoints with free tiers |

## Related Open-Core & Hosted Ecosystem

- [org-brain-generator (v0.11.0)](https://github.com/Amarel-Taylor-Scott/org-brain-generator) - MIT pure-stdlib composable Analog `0-100` Epistemic Org Brain generator with `46` CLI subcommands, `16` JSON-RPC 2.0 STDIO + HTTP `/mcp/v1` MCP tools, `70%` default usable confidence floor, Pre-Action `70%` Analog Co-Pilot Gate, Zero-API Computer-Use screen harvesting & Set-of-Mark journey engine, bidirectional Obsidian/Markdown vault sync, and [SKILL.md](https://github.com/Amarel-Taylor-Scott/org-brain-generator/blob/ab2f552e7418e7951898ddfc533d52ee2dcc9599/SKILL.md).
- [Teleion Labs Computer-Use Onboarding & Pre-Click 70% Co-Pilot](https://teleionlabs.com/computer-use) - Free Zero-API legacy app, DOM, and file harvester with read-only fenced leases, `OS-14` local PII scrubbing, fail-closed `human_handoff_required` gates, RFC 8785 JCS pre-click receipts, and the `computer-use-org-brain-onboarding` agent skill workflow.
- [Playground #18: Zero-API Screen-to-Org-Brain Refinery & Pre-Click 70% Co-Pilot](https://amarel-taylor-scott.github.io/playgrounds/screen-to-org-brain-refinery/) and [Playground #17: Computer-Use Set-of-Mark & JCS Journey Replay Studio](https://amarel-taylor-scott.github.io/playgrounds/computer-use-journey-studio/) - Browser-native, zero-upload Computer-Use verification studios inside [21 Zero-Signup Interactive Playgrounds](https://amarel-taylor-scott.github.io/playgrounds/).
- [Teleion Labs Free Org Brain & 0-100 Analog Grader](https://teleionlabs.com/grader) - Free hosted Vector + Graph MCP Org Brain ([app.teleionlabs.com/start](https://app.teleionlabs.com/start)) and continuous `0-100` analog confidence & contention grader.
- [Teleion Game Studios & Fox Warp Party 3D Showcase](https://teleion-fox-mega-arcade.ta-amps.workers.dev/) - `175` playable browser 3D, WebGL2, and arcade titles across `10` studios.

## License

MIT License - see [LICENSE](LICENSE) for details.

---

**92 providers** across **18 categories** - Last generated: 2026-12-21 10:52 UTC

Built with ❤️ by [Amarel Taylor Scott](https://github.com/Amarel-Taylor-Scott)

# Enterprise RAG Platform

Open-source, self-hosted document search and question-answering for enterprise knowledge bases.

## Architecture

```text
React + TypeScript UI
          |
      FastAPI API ---- JWT/OIDC identity
          |
  Access policy engine (tenant -> collection -> document)
          |
  LangGraph orchestration
    |       |        |
 ingest  retrieve  answer
    |       |        |
 MinIO  Qdrant  Ollama/OpenAI-compatible LLM
          |
      PostgreSQL metadata, audit, feedback
```

The platform is local-first and vendor-neutral. Every retrieval request is scoped by the authenticated user's tenant and collection permissions before vector search. Answers must cite source chunks; when evidence is insufficient, the system refuses to guess.

## Planned capabilities

- PDF, DOCX, Markdown, HTML and text ingestion
- Semantic chunking with deterministic metadata
- Hybrid retrieval: dense vectors + lexical/BM25 reranking
- LangGraph answer workflow with guardrails and citation validation
- Collection-level RBAC and document-level ACL hooks
- Audit events, ingestion status, feedback and health endpoints
- OpenAPI API, Docker Compose deployment, and local Ollama support

## Quick start

```bash
cp .env.example .env
docker compose up --build
```

API: http://localhost:8000/docs  |  UI: http://localhost:5173

## Development

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\Activate.ps1
pip install -e '.[dev]'
pytest
```

## License

Apache-2.0. See [LICENSE](LICENSE).

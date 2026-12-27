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

## Phase 1 status

Phase 1 is complete locally and committed. It establishes the secure engineering foundation before adding persistent infrastructure.

- Versioned FastAPI API with live/readiness health endpoints
- Centralized environment configuration and restrictive CORS defaults
- Collection-scope enforcement before ingestion and search
- Typed domain models and application service boundaries
- Locked dependency ranges and Ruff quality checks
- GitHub Actions CI for backend and frontend builds
- Local Docker Compose topology for API, UI, PostgreSQL, Qdrant and MinIO

The current retrieval implementation is intentionally an adapter seam for Phase 4. It is not presented as production-grade vector retrieval yet.

## Planned capabilities

- PDF, DOCX, Markdown, HTML and text ingestion
- Semantic chunking with deterministic metadata
- Hybrid retrieval: dense vectors + lexical/BM25 reranking
- LangGraph answer workflow with guardrails and citation validation
- Collection-level RBAC and document-level ACL hooks
- Audit events, ingestion status, feedback and health endpoints
- OpenAPI API, Docker Compose deployment, and local Ollama support

## Phase roadmap

1. **Foundation** — security defaults, code quality, CI, health checks and reliable local startup. *(complete)*
2. **Identity** — Keycloak OIDC, tenants, RBAC, audit events and document ACLs. *(in progress)*
3. **Ingestion** — MinIO uploads, Celery workers, parsers, OCR, retries and document versions. *(in progress)*
4. **Retrieval** — Qdrant embeddings, semantic chunking, hybrid search and reranking. *(in progress: Qdrant and hybrid rank fusion added)*
5. **Answering** — LangGraph orchestration, citations, guardrails and streaming responses. *(in progress: Ollama and citation guardrails added)*
6. **Console** — collection administration, uploads, chat history, source previews and feedback.
7. **Operations** — evaluation datasets, OpenTelemetry, Prometheus, Grafana and Kubernetes deployment. *(in progress: request IDs, structured logging and Prometheus metrics added)*

Persistence now includes SQLAlchemy models and an Alembic migration for tenant and collection boundaries. Runtime repositories will be wired to this layer in the next persistence increment.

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

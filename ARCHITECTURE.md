# Architecture Decision Record

## Goals

Provide a secure, explainable RAG service that can run entirely on infrastructure owned by the operator. The first release optimizes for correctness, inspectability and a clean extension boundary over distributed-scale complexity.

## Components

- **API**: FastAPI, Pydantic and SQLAlchemy. REST endpoints for auth context, collections, documents, search, chat, feedback and health.
- **Workflow**: LangGraph state machine: authorize -> retrieve -> rerank -> generate -> validate citations -> return/refuse.
- **Metadata**: PostgreSQL stores tenants, users, collections, permissions, document lifecycle state and audit events.
- **Object storage**: MinIO via the S3 API stores source files and normalized artifacts.
- **Vector store**: Qdrant stores embeddings and payload filters. FAISS remains a supported embedded adapter for tests and small installs.
- **Lexical search**: PostgreSQL full-text search initially; adapter boundary allows OpenSearch later.
- **Models**: Ollama by default for local embeddings and chat; any OpenAI-compatible endpoint can be configured.
- **Frontend**: React + Vite + TypeScript, with collection-scoped chat and source inspection.

## Security invariants

1. No retrieval call executes without an authorization scope.
2. Collection filters are applied inside the vector/lexical query, never after retrieval.
3. Prompt context is labeled untrusted and cannot override system policy.
4. The answer validator rejects unsupported claims and missing citations.
5. Audit events record actor, tenant, collection, query, decision and source IDs.

## Delivery plan

1. Scaffold repo, contracts, local infrastructure and health checks.
2. Implement authorization-aware ingestion and retrieval adapters.
3. Add LangGraph Q&A workflow with refusal/citation guardrails.
4. Build the web console and integration tests.
5. Harden deployment, documentation, CI, license and public release.

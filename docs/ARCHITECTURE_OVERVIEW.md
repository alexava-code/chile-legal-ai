# Educational architecture overview

This is a proposed reference architecture, not a deployed system. Commercial implementation details are intentionally excluded from this public repository.

```mermaid
flowchart TD
 A[Authorized source or synthetic fixture] --> B[Ingestion and validation]
 B --> C[Document store and metadata]
 C --> D[Chunking and embedding inference]
 D --> E[Retrieval index]
 F[User query] --> G[Backend API]
 G --> E
 E --> H[Evidence selection]
 H --> I[Local or hosted language model]
 I --> J[Cited response or abstention]
```

## Technology choices to evaluate
| Layer | Local candidate | Azure equivalent | AWS equivalent |
|---|---|---|---|
| Files | Local storage | Blob Storage | S3 |
| Metadata | PostgreSQL | Azure Database for PostgreSQL | RDS PostgreSQL |
| Processing | Python; Spark only if justified | Container Apps Jobs | ECS scheduled tasks |
| API | FastAPI | Container Apps | ECS/Fargate |
| Model | Open-weight embedding/LLM runtime | Managed or self-hosted compute | Managed or self-hosted compute |
| Secrets | Local environment excluded from Git | Key Vault | Secrets Manager |
| Monitoring | Structured logs | Azure Monitor | CloudWatch |

## Design principles
Separate ingestion from query processing. Use hashes, source identifiers, checkpoints and versioned indexes; reprocess only changed material. Evaluate lexical and semantic retrieval before selecting a model. Measure recall@k, citation correctness, abstention, latency, memory and cost. Use local synthetic fixtures first; cloud resources require explicit budget approval. Validate licenses and authorized access before using external corpora. No private data or production endpoints belong in this public repository.

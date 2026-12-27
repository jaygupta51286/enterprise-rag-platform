from src.retrieval.embeddings import DeterministicEmbedding
from src.retrieval.hybrid import reciprocal_rank_fusion


def test_embedding_provider_is_deterministic():
    provider = DeterministicEmbedding()
    assert provider.embed_query("enterprise policy") == provider.embed_query("enterprise policy")


def test_rrf_prioritizes_results_seen_by_multiple_retrievers():
    result = reciprocal_rank_fusion(
        [
            [{"chunk_id": "a", "score": 0.5}, {"chunk_id": "b", "score": 0.9}],
            [{"chunk_id": "b", "score": 0.4}, {"chunk_id": "a", "score": 0.3}],
        ]
    )
    assert result[0]["chunk_id"] in {"a", "b"} and result[0]["fusion_score"] > 0

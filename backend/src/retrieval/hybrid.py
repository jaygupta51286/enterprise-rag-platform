from collections import defaultdict


def reciprocal_rank_fusion(
    result_sets: list[list[dict]], limit: int = 10, constant: int = 60
) -> list[dict]:
    scores = defaultdict(float)
    records = {}
    for results in result_sets:
        for rank, result in enumerate(results, start=1):
            key = result["chunk_id"]
            scores[key] += 1 / (constant + rank)
            records[key] = result
    ranked = sorted(records, key=lambda key: scores[key], reverse=True)[:limit]
    return [{**records[key], "fusion_score": round(scores[key], 6)} for key in ranked]

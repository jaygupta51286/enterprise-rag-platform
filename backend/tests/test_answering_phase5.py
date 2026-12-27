from src.answering.workflow import build_answer_graph


def test_answer_workflow_refuses_without_evidence():
    result = build_answer_graph().invoke(
        {"question": "unknown", "evidence": [], "answer": "", "grounded": False}
    )
    assert result["grounded"] is False
    assert "sufficient evidence" in result["answer"]

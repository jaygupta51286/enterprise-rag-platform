from src.answering.guardrails import Evidence, build_context, validate_answer


def test_context_labels_sources_as_untrusted_evidence():
    context = build_context([Evidence("chunk-1", "policy text", "handbook.md")])
    assert "[SOURCE chunk-1 | handbook.md]" in context


def test_answer_requires_citation():
    evidence = [Evidence("chunk-1", "policy text", "handbook.md")]
    assert validate_answer("The answer [SOURCE chunk-1]", evidence)
    assert not validate_answer("Unsupported answer", evidence)

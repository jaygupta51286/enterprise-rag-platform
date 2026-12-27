from src.main import app


def test_request_context_middleware_is_registered():
    assert any("RequestContextMiddleware" in str(m.cls) for m in app.user_middleware)

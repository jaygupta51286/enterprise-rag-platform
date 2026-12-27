from src.observability.metrics import metrics_response


def test_metrics_endpoint_returns_prometheus_payload():
    response = metrics_response()
    assert response.status_code == 200
    assert "atlas_http_requests_total" in response.body.decode()

from app import create_app


def test_dashboard_loads():
    response = create_app().test_client().get("/")
    assert response.status_code == 200
    assert b"Stockroom" in response.data

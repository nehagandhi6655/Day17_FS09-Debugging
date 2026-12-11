
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert "running" in response.json()["message"]


@patch("app.main.collection.query")
@patch("app.main.gemini.models.embed_content")
def test_search_returns_three_results(mock_embed, mock_query):

    mock_embed.return_value.embeddings = [
        type("Embedding", (), {
            "values": [0.1] * 768
        })()
    ]

    mock_query.return_value = {
        "ids": [["T101", "T108", "T105"]],
        "documents": [[
            "Login failure",
            "Account locked",
            "Password reset issue"
        ]],
        "distances": [[0.2, 0.3, 0.4]]
    }

    response = client.post(
        "/search",
        json={"query": "login problem"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_suggestions"] == 3
    assert len(data["suggestions"]) == 3
    assert data["suggestions"][0]["ticket_id"] == "T101"


def test_empty_query():
    response = client.post(
        "/search",
        json={"query": "   "}
    )

    assert response.status_code == 400

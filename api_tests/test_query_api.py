import json
from pathlib import Path

import pytest
import requests

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


def load_cases():
    file_path = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "golden_questions.json"
    )

    with open(file_path, encoding="utf-8") as f:
        return json.load(f)


@pytest.mark.parametrize(
    "case",
    load_cases(),
    ids=lambda case: case["name"]
)
def test_query_api(case):

    headers = {
        "X-User-Region": case["region"],
        "X-User-Role": case["role"]
    }

    response = requests.post(
        f"{BASE_URL}/query",
        headers=headers,
        json={
            "question": case["question"]
        }
    )

    assert response.status_code == 200

    body = response.json()

    # Ensure response exists
    assert body is not None

    print("\nResponse:")
    print(body)
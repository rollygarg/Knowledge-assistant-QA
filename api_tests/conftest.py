import pytest

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
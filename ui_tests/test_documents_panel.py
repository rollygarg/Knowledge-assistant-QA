BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


def test_homepage_loads(page):

    page.goto(BASE_URL)

    assert "Knowledge" in page.title()
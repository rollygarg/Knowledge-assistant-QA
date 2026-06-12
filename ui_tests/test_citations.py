BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


def test_page_loads(page):

    page.goto(BASE_URL)

    assert page.url.startswith(BASE_URL)
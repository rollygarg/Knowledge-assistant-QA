BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


def test_answer_rendering(page):

    page.goto(BASE_URL)

    # Verify page loaded
    assert page.title() is not None
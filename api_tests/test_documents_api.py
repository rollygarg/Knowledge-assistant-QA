import requests

BASE_URL = "https://main-knowledge-assistant.newpage.workers.dev"


def test_employee_documents():

    headers = {
        "X-User-Region": "Americas",
        "X-User-Role": "Employee"
    }

    response = requests.get(
        f"{BASE_URL}/documents",
        headers=headers
    )

    assert response.status_code == 200

    print("\nEmployee documents:")
    print(response.json())


def test_engineering_documents():

    headers = {
        "X-User-Region": "Americas",
        "X-User-Role": "Engineering"
    }

    response = requests.get(
        f"{BASE_URL}/documents",
        headers=headers
    )

    assert response.status_code == 200

    print("\nEngineering documents:")
    print(response.json())


def test_manager_documents():

    headers = {
        "X-User-Region": "Americas",
        "X-User-Role": "Manager"
    }

    response = requests.get(
        f"{BASE_URL}/documents",
        headers=headers
    )

    assert response.status_code == 200

    print("\nManager documents:")
    print(response.json())


def test_finance_documents():

    headers = {
        "X-User-Region": "Americas",
        "X-User-Role": "Finance"
    }

    response = requests.get(
        f"{BASE_URL}/documents",
        headers=headers
    )

    assert response.status_code == 200

    print("\nFinance documents:")
    print(response.json())
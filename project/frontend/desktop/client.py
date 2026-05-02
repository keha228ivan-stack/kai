import requests

API_URL = "http://127.0.0.1:8000"


def login(username: str, password: str) -> str:
    response = requests.post(
        f"{API_URL}/auth/login",
        data={"username": username, "password": password},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()["access_token"]


def get_courses(token: str):
    response = requests.get(
        f"{API_URL}/courses",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    access_token = login("employee", "employee123")
    courses = get_courses(access_token)
    print(courses)

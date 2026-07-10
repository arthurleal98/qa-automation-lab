import requests
from faker import Faker


def main():
    fake = Faker()
    url_base = "https://demoqa.com"

    payload = {
        "userName": fake.user_name(),
        "password": fake.password(
            length=12,
            special_chars=True,
            digits=True,
            upper_case=True,
            lower_case=True,
        ),
    }

    print(f"Payload: {payload}")

    response = requests.post(
        f"{url_base}/Account/v1/User",
        json=payload,
        timeout=15,
    )

    print(f"Status Code: {response.status_code}")
    print(f"Content-Type: {response.headers.get('Content-Type')}")

    try:
        print(f"Response Body: {response.json()}")
    except requests.exceptions.JSONDecodeError:
        print(f"Resposta não JSON: {response.text or '<corpo vazio>'}")

    response.raise_for_status()


if __name__ == "__main__":
    main()

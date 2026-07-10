import secrets
import string
from random import SystemRandom
from uuid import uuid4

import requests

from behave import given, then, when
from behave.api.pending_step import StepNotImplementedError
from faker import Faker


fake = Faker()
secure_random = SystemRandom()
url_base = "https://demoqa.com"


def gerar_senha(tamanho=10):
    caracteres = [
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.digits),
        "*",
    ]
    caracteres.extend(
        secrets.choice(string.ascii_letters + string.digits)
        for _ in range(tamanho - len(caracteres))
    )
    secure_random.shuffle(caracteres)
    return "".join(caracteres)


@given(u'que eu crio um usuário')
def step_impl(context):
    context.session = requests.Session()

    # A senha segue a regra "Passwords must have at least one non alphanumeric character, one digit ('0'-'9'), one uppercase ('A'-'Z'), one lowercase ('a'-'z'), one special character and Password must be eight characters or longer." O caracter especial deve ser "*"
    context.user = {
        "userName": f"{fake.user_name()}_{uuid4().hex[:8]}",
        "password": gerar_senha(tamanho=10)
    }

    context.response = context.session.post(
        f"{url_base}/Account/v1/User",
        json=context.user,
        timeout=15
    )

    assert context.response.status_code == 201, (
        f"Falha ao criar usuário: {context.response.status_code} - "
        f"{context.response.text}"
    )

    content_type = context.response.headers.get("Content-Type", "")
    assert "application/json" in content_type.lower(), (
        f"Content-Type inesperado: {content_type}"
    )

    context.user_data = context.response.json()
    assert context.user_data.get("username") == context.user["userName"], (
        f"Usuário retornado é diferente do enviado: {context.user_data}"
    )

    context.user_id = context.user_data.get("userID")
    assert context.user_id, f"A API não retornou o userID: {context.user_data}"


@when(u'gero um token de acesso')
def step_impl(context):
    context.token_response = context.session.post(
        f"{url_base}/Account/v1/GenerateToken",
        json=context.user,
        timeout=15
    )

    assert context.token_response.status_code == 200, (
        f"Falha ao gerar token: {context.token_response.status_code} - "
        f"{context.token_response.text}"
    )

    context.token_data = context.token_response.json()
    assert context.token_data.get("status") == "Success", (
        f"Falha ao gerar token: {context.token_data}"
    )

    context.token_access = context.token_data.get("token")
    assert context.token_access, (
        f"A API não retornou o token: {context.token_data}"
    )

    context.session.headers.update({
        "Authorization": f"Bearer {context.token_access}",
        "Accept": "application/json",
    })

@when(u'confirmo se o usuário criado está autorizado')
def step_impl(context):
    context.auth_response = context.session.post(
        f"{url_base}/Account/v1/Authorized",
        json=context.user,
        timeout=15
    )

    assert context.auth_response.status_code == 200, (
        f"Falha ao verificar autorização: {context.auth_response.status_code} - "
        f"{context.auth_response.text}"
    )

    context.is_authorized = context.auth_response.json()
    assert context.is_authorized is True, (
        f"Usuário não autorizado: {context.is_authorized}"
    )

@when(u'listo os livros disponíveis')
def step_impl(context):
    context.books_response = context.session.get(
        f"{url_base}/BookStore/v1/Books",
        timeout=15
    )

    assert context.books_response.status_code == 200, (
        f"Falha ao listar livros: {context.books_response.status_code} - "
        f"{context.books_response.text}"
    )

    context.books = context.books_response.json().get("books", [])
    assert len(context.books) >= 2, (
        f"A API retornou menos de dois livros: {context.books}"
    )

    context.selected_books = context.books[:2]

@when(u'alugo dois livros de livre escolha')
def step_impl(context):
    book_ids = [book["isbn"] for book in context.selected_books]
    context.rent_response = context.session.post(
        f"{url_base}/BookStore/v1/Books",
        json={
            "userId": context.user_id,
            "collectionOfIsbns": [{"isbn": book_id} for book_id in book_ids]
        },
        timeout=15
    )

    assert context.rent_response.status_code == 201, (
        f"Falha ao alugar livros: {context.rent_response.status_code} - "
        f"{context.rent_response.text}"
    )


@then(u'listo os detalhes do usuário com os livros escolhidos')
def step_impl(context):
    context.user_details_response = context.session.get(
        f"{url_base}/Account/v1/User/{context.user_id}",
        timeout=15
    )

    assert context.user_details_response.status_code == 200, (
        f"Falha ao listar detalhes do usuário: {context.user_details_response.status_code} - "
        f"{context.user_details_response.text}"
    )

    user_details = context.user_details_response.json()
    rented_books = user_details.get("books", [])
    rented_book_ids = {book["isbn"] for book in rented_books}
    selected_book_ids = {book["isbn"] for book in context.selected_books}

    assert rented_book_ids == selected_book_ids, (
        f"Os livros alugados não correspondem aos escolhidos: "
        f"Alugados: {rented_book_ids}, Escolhidos: {selected_book_ids}"
    )
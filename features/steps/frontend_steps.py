from pathlib import Path

from behave import given, then, when
from pages.elements_page import ElementsPage
from pages.home_page import HomePage
from pages.forms_page import FormsPage
from pages.alerts_page import AlertsPage
from faker import Faker


fake = Faker()


def generate_record():
    return {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.unique.email(),
        "age": fake.random_int(min=18, max=65),
        "salary": fake.random_int(min=1_500, max=25_000),
        "department": fake.job(),
    }


def fill_record_form(elements_page, record):
    elements_page.fill_first_name(record["first_name"])
    elements_page.fill_last_name(record["last_name"])
    elements_page.fill_email(record["email"])
    elements_page.fill_age(record["age"])
    elements_page.fill_salary(record["salary"])
    elements_page.fill_department(record["department"])
    elements_page.submit_registration()

@given(u'que eu acesso o site "https://demoqa.com/"')
def step_impl(context):
    context.home_page = HomePage(context.driver, "https://demoqa.com")
    context.home_page.open()

    assert context.home_page.is_loaded(), (
        "A página inicial não foi carregada corretamente."
    )



@when(u'eu escolho a opção "{option}" na página inicial')
def step_impl(context, option):
    assert context.home_page.element_page_is_visible(option), (
        f"A opção '{option}' não está visível na página inicial."
    )
    context.home_page.open_page(option)

@when(u'preencho todo o formulário com valores aleatórios')
def step_impl(context):
    context.forms_page = FormsPage(context.driver, "https://demoqa.com")
    context.forms_page.open_practice_form()

    assert context.forms_page.is_visible(context.forms_page.NAME_FIELD), (
        "A página de Practice Form não foi carregada corretamente."
    )

    # Preenchendo o formulário com valores aleatórios
    context.forms_page.fill_name(fake.first_name())
    context.forms_page.fill_last_name(fake.last_name())
    context.forms_page.fill_email(fake.email())
    context.forms_page.select_gender(fake.random_element(elements=['male', 'female', 'other']))
    # preciso que o telefone tenha 10 dígitos, então vou gerar um número aleatório com 10 dígitos
    context.forms_page.fill_phone(fake.random_number(digits=10, fix_len=True))
    # o formato de data segue esse "11 jun 1998"
    context.forms_page.fill_birth_date(fake.date_of_birth(minimum_age=18, maximum_age=65).strftime("%d %b %Y"))
    context.forms_page.fill_subjects(fake.random_number(digits=1, fix_len=3))
    context.forms_page.select_hobbies([fake.random_element(elements=['sports', 'reading', 'music'])])
    context.forms_page.fill_current_address(fake.address())
    context.forms_page.select_state(fake.random_number(digits=1, fix_len=2))
    context.forms_page.select_city(fake.random_number(digits=1, fix_len=2))

@when('insiro o arquivo "{file_name}" no campo de upload')
def step_impl(context, file_name):
    project_root = Path(__file__).resolve().parents[2]
    file_path = project_root / "resources" / file_name
    context.forms_page.upload_file(file_path)


@when(u'submeto o formulário')
def step_impl(context):
    context.forms_page.submit_form()


@then(u'garanto que um pop-up foi aberto após o submit')
def step_impl(context):
    assert context.forms_page.get_title_popup() == "Thanks for submitting the form", (
        "O pop-up não foi aberto corretamente após o submit do formulário."
    )


@then(u'fecho o pop-up')
def step_impl(context):
    context.forms_page.close_popup()
    assert context.forms_page.is_invisible(context.forms_page.TITLE_POPUP_TEXT), (
        "O pop-up não foi fechado corretamente."
    )






@when(u'clico no botão "new Windows"')
def step_impl(context):
    context.alerts_page.click_button("New Window")
    


@then(u'certifico que uma nova janela foi aberta')
def step_impl(context):

    context.alerts_page.switch_to_window(1)

    assert context.alerts_page.driver.window_handles[1] != context.alerts_page.driver.window_handles[0], (
        "A nova janela não foi aberta corretamente."
    )

@then(u'valido a mensagem "This is a sample page" na nova janela')
def step_impl(context):
    assert context.alerts_page.has_a_text_in_body("This is a sample page"), (
        "A mensagem 'This is a sample page' não foi encontrada na nova janela."
    )


@then(u'fecho a nova janela')
def step_impl(context):

    context.alerts_page.driver.close()
    context.alerts_page.switch_to_window(0)

    assert len(context.alerts_page.driver.window_handles) == 1, (
        "A nova janela não foi fechada corretamente."
    )


@when(u'clico no link "Browser Windows"')
def step_impl(context):
    context.alerts_page = AlertsPage(context.driver, "https://demoqa.com")
    context.alerts_page.open_browser_windows_link()
    

@when(u'clico no link "Web Tables"')
def step_impl(context):
    context.elements_page = ElementsPage(context.driver, "https://demoqa.com")
    context.elements_page.open_web_tables_link()
    



@when(u'crio um novo registro')
def step_impl(context):
    context.elements_page.button_click_by_text("Add")
    context.new_record = generate_record()
    fill_record_form(context.elements_page, context.new_record)


@when(u'crio {quantity:d} novos registros')
def step_impl(context, quantity):
    context.created_records = []
    context.elements_page.set_rows_per_page(20)

    for _ in range(quantity):
        context.elements_page.button_click_by_text("Add")
        record = generate_record()
        fill_record_form(context.elements_page, record)
        context.created_records.append(record)

@when(u'edito o registro criado')
def step_impl(context):
    context.original_record = context.new_record.copy()
    context.elements_page.click_edit_by_email(context.original_record["email"])

    context.new_record = {
        "first_name": fake.first_name(),
        "last_name": fake.last_name(),
        "email": fake.email(),
        "age": fake.random_int(min=18, max=65),
        "salary": fake.random_int(min=1_500, max=25_000),
        "department": fake.job(),
    }

    context.elements_page.fill_first_name(context.new_record["first_name"])
    context.elements_page.fill_last_name(context.new_record["last_name"])
    context.elements_page.fill_email(context.new_record["email"])
    context.elements_page.fill_age(context.new_record["age"])
    context.elements_page.fill_salary(context.new_record["salary"])
    context.elements_page.fill_department(context.new_record["department"])
    context.elements_page.submit_registration()
    context.elements_page.clear_search()

@then(u'deleto o novo registro')
def step_impl(context):
    context.deleted_record = context.new_record.copy()
    context.elements_page.click_delete_by_email(context.deleted_record["email"])


@then(u'verifico se o elemento foi excluido com sucesso')
def step_impl(context):
    deleted_email = context.deleted_record["email"]
    assert context.elements_page.is_record_deleted(deleted_email), (
        f'O registro com o e-mail {deleted_email!r} não foi excluído.'
    )


@then(u'deleto todos os registros criados')
def step_impl(context):
    context.deleted_records = []

    for record in context.created_records:
        if context.elements_page.is_record_present(record["email"]):
            context.elements_page.click_delete_visible_record_by_email(
                record["email"]
            )

        assert context.elements_page.is_record_deleted(record["email"]), (
            f'O registro com o e-mail {record["email"]!r} não foi excluído.'
        )
        context.deleted_records.append(record)


@then(u'verifico se todos os registros foram excluidos com sucesso')
def step_impl(context):
    assert len(context.deleted_records) == len(context.created_records), (
        f'Foram criados {len(context.created_records)} registros, mas apenas '
        f'{len(context.deleted_records)} foram excluídos.'
    )

from pathlib import Path

from behave import given, then, when
from behave.api.pending_step import StepNotImplementedError
from pages.home_page import HomePage
from pages.forms_page import FormsPage
from faker import Faker


fake = Faker()

@given(u'que eu acesso o site "https://demoqa.com/"')
def step_impl(context):
    context.home_page = HomePage(context.driver, "https://demoqa.com")
    context.home_page.open()

    assert context.home_page.is_loaded(), (
        "A página inicial não foi carregada corretamente."
    )



@when(u'eu escolho a opção "Forms" na página inicial')
def step_impl(context):
    assert context.home_page.is_visible(context.home_page.FORMS_CARD), (
        "A página de Forms não foi carregada corretamente."
    )
    context.home_page.open_forms_page()

    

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

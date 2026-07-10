# QA Automation Lab

Projeto de automação de testes para praticar validações de API e web com Python. O cenário atualmente implementado utiliza a Book Store API do [DemoQA](https://demoqa.com/swagger/) e o Behave para descrever o fluxo em Gherkin.

## Cenário automatizado

O teste executa o seguinte fluxo de ponta a ponta:

1. Gera credenciais aleatórias válidas.
2. Cria um usuário na API.
3. Gera um token de acesso.
4. Configura a autenticação Bearer.
5. Confirma que o usuário está autorizado.
6. Consulta os livros disponíveis.
7. Seleciona e vincula dois livros ao usuário.
8. Consulta o usuário e confirma os livros vinculados.

## Tecnologias

- Python
- Behave e Gherkin
- Requests
- Faker
- Selenium, disponível para futuros cenários web

## Pré-requisitos

- Python instalado
- Git instalado
- Acesso à internet para consumir a API do DemoQA

## Instalação

Clone o repositório e acesse a pasta do projeto:

```bash
git clone https://github.com/arthurleal98/qa-automation-lab.git
cd qa-automation-lab
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux ou macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
python -m pip install -r requirements.txt
```

## Execução

Para executar o cenário:

```bash
behave
```

Também é possível executar sem ativar o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\python.exe -m behave
```

Para apenas validar o reconhecimento das features e dos steps, sem chamar a API:

```bash
behave --dry-run
```

## Configuração dos testes web

Os cenários identificados com a tag `@web` iniciam o Selenium automaticamente. As configurações padrão ficam no arquivo `behave.ini`:

```ini
[behave.userdata]
base_url = https://demoqa.com
browser = chrome
headless = false
timeout = 10
page_load_timeout = 30
```

É possível sobrescrever as opções sem alterar o arquivo. Para executar com o Edge em modo headless:

```bash
behave -D browser=edge -D headless=true
```

Os navegadores aceitos são `chrome`, `edge` e `firefox`. O Selenium Manager localiza ou instala o driver compatível automaticamente. É necessário ter o navegador escolhido instalado.

Quando um cenário web falha, uma captura de tela é salva em `reports/screenshots/`. Esse diretório é ignorado pelo Git.

Os Page Objects ficam em `pages/`, fora de `features/`, para separar a interação com as páginas da descrição dos cenários e das definições de steps.

## Estrutura do projeto

```text
qa-automation-lab/
|-- config/
|   |-- settings.py
|   `-- webdriver_factory.py
|-- features/
|   |-- environment.py
|   |-- desafio_api_parte01.feature
|   |-- desafio_frontend_parte02.feature
|   `-- steps/
|       |-- api_steps.py
|       `-- api.py
|-- pages/
|   `-- base_page.py
|-- resources/
|   `-- upload.txt
|-- .gitignore
|-- behave.ini
|-- README.md
`-- requirements.txt
```

## Observações

- Os usuários e as senhas são gerados dinamicamente durante cada execução.
- O token é mantido somente no contexto do cenário e não é gravado no repositório.
- O teste depende da disponibilidade do serviço externo DemoQA.

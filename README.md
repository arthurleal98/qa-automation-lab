# QA Automation Lab

Projeto de automação de testes de API e interface web desenvolvido em Python. Os testes utilizam o [DemoQA](https://demoqa.com/) como aplicação de demonstração, o Behave para especificação dos cenários em Gherkin e o padrão Page Object para organizar as interações com as páginas.

## Cenários automatizados

### API — Book Store

O cenário de API executa um fluxo completo de reserva de livros:

1. Gera credenciais aleatórias com Faker.
2. Cria um usuário.
3. Gera o token de autenticação.
4. Confirma que o usuário está autorizado.
5. Consulta os livros disponíveis.
6. Vincula dois livros ao usuário.
7. Consulta o usuário e valida os livros vinculados.

### Web — Forms

O cenário de formulário:

1. Acessa a área `Forms`.
2. Preenche o Practice Form com dados aleatórios.
3. Faz upload do arquivo `resources/upload.txt`.
4. Submete o formulário.
5. Valida e fecha o pop-up de confirmação.

### Web — Browser Windows

O cenário de janelas:

1. Acessa `Alerts, Frame & Windows`.
2. Abre uma nova janela.
3. Alterna o foco do Selenium para a nova janela.
4. Valida a mensagem exibida.
5. Fecha a janela e retorna para a janela principal.

### Web — Web Tables

Os cenários de tabela:

- Criam um registro com dados aleatórios.
- Localizam o registro pelo e-mail.
- Editam o registro com um novo conjunto de dados.
- Excluem o registro e confirmam que ele desapareceu.
- Criam 12 registros dinamicamente e validam a exclusão de todos eles.

Os registros gerados são mantidos apenas no contexto da execução.

## Tecnologias

- Python
- Behave e Gherkin
- Selenium WebDriver
- Requests
- Faker
- Page Object Model

## Pré-requisitos

- Python 3 instalado.
- Git instalado.
- Chrome, Edge ou Firefox instalado.
- Acesso à internet para utilizar o DemoQA.

O Selenium Manager localiza ou instala automaticamente o driver compatível com o navegador selecionado.

## Instalação

Clone o repositório e acesse sua pasta:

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

Execute todos os cenários a partir da raiz do projeto:

```bash
behave
```

No Windows, também é possível executar sem ativar o ambiente virtual:

```powershell
.\.venv\Scripts\python.exe -m behave
```

### Executar somente os testes de API

```bash
behave features/desafio_api_parte01.feature
```

### Executar somente os testes web

```bash
behave --tags=@web
```

### Executar uma feature web específica

```bash
behave features/desafio_frontend_parte02_forms.feature
behave features/desafio_frontend_parte02_alerts.feature
behave features/desafio_frontend_parte02_elements.feature
```

### Executar somente o cenário dinâmico de Web Tables

```bash
behave features/desafio_frontend_parte02_elements.feature --name "Criar e excluir 12 registros dinamicamente"
```

### Validar features e steps sem executar os testes

```bash
behave --dry-run
```

## Configuração dos testes web

Os cenários identificados com `@web` iniciam o Selenium automaticamente. A configuração padrão está no arquivo `behave.ini`:

```ini
[behave.userdata]
base_url = https://demoqa.com
browser = chrome
headless = false
timeout = 10
page_load_timeout = 30
```

Os navegadores aceitos são:

- `chrome`
- `edge`
- `firefox`

As configurações podem ser sobrescritas pela linha de comando. Exemplo com Edge em modo headless:

```bash
behave --tags=@web -D browser=edge -D headless=true
```

Também podem ser utilizadas variáveis de ambiente. No PowerShell:

```powershell
$env:BROWSER = "firefox"
$env:HEADLESS = "true"
behave --tags=@web
```

As variáveis disponíveis são `BASE_URL`, `BROWSER`, `HEADLESS`, `TIMEOUT` e `PAGE_LOAD_TIMEOUT`.

## Evidências de falha

Quando um cenário web falha, o hook configurado em `features/environment.py` tenta salvar uma captura de tela em:

```text
reports/screenshots/
```

Esse diretório é ignorado pelo Git.

## Estrutura do projeto

```text
qa-automation-lab/
|-- config/
|   |-- __init__.py
|   |-- settings.py
|   `-- webdriver_factory.py
|-- features/
|   |-- environment.py
|   |-- desafio_api_parte01.feature
|   |-- desafio_frontend_parte02_alerts.feature
|   |-- desafio_frontend_parte02_elements.feature
|   |-- desafio_frontend_parte02_forms.feature
|   `-- steps/
|       |-- api_steps.py
|       `-- frontend_steps.py
|-- pages/
|   |-- __init__.py
|   |-- alerts_page.py
|   |-- base_page.py
|   |-- elements_page.py
|   |-- forms_page.py
|   `-- home_page.py
|-- resources/
|   `-- upload.txt
|-- reports/
|   `-- screenshots/
|-- behave.ini
|-- requirements.txt
`-- README.md
```

## Organização da automação

- As features descrevem o comportamento esperado em português utilizando Gherkin.
- Os steps conectam as frases das features ao código Python.
- Os Page Objects concentram os localizadores e as interações do Selenium.
- O arquivo `features/environment.py` controla a criação e o encerramento do navegador.
- As configurações são carregadas por `config/settings.py`.
- Dados sensíveis ou temporários, como credenciais e tokens, permanecem somente no contexto do cenário.

## Observações

- Execute o Behave na raiz do projeto para que os pacotes `config` e `pages` sejam encontrados corretamente.
- Os dados são gerados novamente a cada execução e não são persistidos no repositório.
- Os testes dependem da disponibilidade e da estrutura atual do DemoQA.
- Alterações no HTML do DemoQA podem exigir atualização dos localizadores dos Page Objects.

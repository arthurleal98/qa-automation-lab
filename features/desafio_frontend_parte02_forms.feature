# language: pt
@web
Funcionalidade: Forms
    Cenário: Teste de cadastro na tela de "Forms" do site "https://demoqa.com/"
        Dado que eu acesso o site "https://demoqa.com/"
        Quando eu escolho a opção "Forms" na página inicial
        E preencho todo o formulário com valores aleatórios
        E insiro o arquivo "upload.txt" no campo de upload
        E submeto o formulário
        Então garanto que um pop-up foi aberto após o submit
        E fecho o pop-up

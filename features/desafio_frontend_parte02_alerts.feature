#language: pt
@web
Funcionalidade: Alerts, Frame & Windows
    Cenário: Teste de alertas na tela de "Alerts, Frame & Windows" do site "https://demoqa.com/"
        Dado que eu acesso o site "https://demoqa.com/"
        Quando eu escolho a opção "Alerts, Frame & Windows" na página inicial
        E clico no link "Browser Windows"
        E clico no botão "new Windows" 
        Então certifico que uma nova janela foi aberta
        E valido a mensagem "This is a sample page" na nova janela
        E fecho a nova janela
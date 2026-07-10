#language: pt   

@web
Funcionalidade: Elements
    Cenário: Teste de elementos na tela de "Elements" do site "https://demoqa.com/"
        Dado que eu acesso o site "https://demoqa.com/"
        Quando eu escolho a opção "Elements" na página inicial
        E clico no link "Web Tables"
        E crio um novo registro
        E edito o registro criado
        Então deleto o novo registro 
        E verifico se o elemento foi excluido com sucesso

    Cenário: Criar e excluir 12 registros dinamicamente
        Dado que eu acesso o site "https://demoqa.com/"
        Quando eu escolho a opção "Elements" na página inicial
        E clico no link "Web Tables"
        E crio 12 novos registros
        Então deleto todos os registros criados
        E verifico se todos os registros foram excluidos com sucesso

# language: pt
Funcionalidade: Reserva de livros pela API
    Cenário: Fluxo de reserva de livros
        Dado que eu crio um usuário
        Quando gero um token de acesso
        E confirmo se o usuário criado está autorizado
        E listo os livros disponíveis
        E alugo dois livros de livre escolha
        Então listo os detalhes do usuário com os livros escolhidos
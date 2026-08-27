Sobre o projeto

Este projeto tem como objetivo criar um sistema simples para o gerenciamento de uma biblioteca.

O sistema deverá permitir, futuramente, o cadastro e o controle de livros, usuários e empréstimos.

Nesta Sprint 0, o objetivo é apenas planejar como o sistema será organizado antes de começar a programação.

Entidades do sistema

As principais entidades do sistema serão:

Livro
Usuário
Empréstimo
Livro

Representa os livros cadastrados na biblioteca.

Informações:
Título
Autor
ISBN
Categoria
Disponibilidade
Comportamentos:
Verificar se está disponível
Ser emprestado
Ser devolvido
Usuário

Representa uma pessoa cadastrada na biblioteca.

Informações:
Nome
E-mail
Número de identificação
Comportamentos:
Pegar um livro emprestado
Devolver um livro
Consultar seus empréstimos
Empréstimo

Representa o empréstimo de um livro para um usuário.

Informações:
Usuário
Livro
Data do empréstimo
Data de devolução
Status
Comportamentos:
Registrar empréstimo
Registrar devolução
Verificar se o empréstimo está ativo
Relacionamentos

Um usuário pode realizar empréstimos.

Um livro pode ser emprestado para um usuário.

A entidade Empréstimo será responsável por ligar o usuário ao livro.

Exemplo:

Usuário
   ↓
Empréstimo
   ↓
Livro

Um usuário pode realizar vários empréstimos.

Um livro não pode estar emprestado para duas pessoas ao mesmo tempo.

Regras do sistema

Algumas regras importantes serão:

O usuário precisa estar cadastrado.
O livro precisa estar cadastrado.
O livro precisa estar disponível.
Um livro não pode ser emprestado para duas pessoas ao mesmo tempo.
Quando o livro for devolvido, ele volta a ficar disponível.

Organização inicial do projeto
projeto-biblioteca/
│
├── README.md
├── main.py
│
└── src/
    ├── livro.py
    ├── usuario.py
    └── emprestimo.py

Função de cada arquivo:
livro.py → informações e comportamentos dos livros.
usuario.py → informações e comportamentos dos usuários.
emprestimo.py → controle dos empréstimos.
main.py → arquivo principal do programa.
README.md → documentação do projeto.

Dificuldades e decisões

A parte que exigiu mais atenção foi pensar em como relacionar os usuários e os livros.

A solução escolhida foi utilizar a entidade Empréstimo, que será responsável por registrar qual usuário pegou determinado livro.

Algumas regras poderão ser definidas melhor nas próximas Sprints, como:

Quantidade máxima de livros por usuário.
Prazo para devolução.
Possíveis multas por atraso.
Conclusão

Nesta Sprint 0 foi realizado o planejamento inicial do sistema.

Foram definidas:

As principais entidades.
As informações de cada entidade.
Os possíveis comportamentos.
Os relacionamentos.
Algumas regras do sistema.
A organização inicial dos arquivos.

Esse planejamento será utilizado como base para o desenvolvimento do sistema nas próximas Sprints.

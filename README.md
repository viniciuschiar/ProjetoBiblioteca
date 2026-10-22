# Projeto Biblioteca — Sprint 2

## Objetivo
Sistema de terminal em Python para cadastrar livros e usuários, realizar empréstimos e consultar a disponibilidade dos livros.

## Arquivos
- `main.py`: menu e interação com o usuário.
- `livro.py`: classe Livro e controle de disponibilidade.
- `usuario.py`: classe Usuario.
- `emprestimo.py`: classe Emprestimo, com usuário, livro, data e status.
- `biblioteca.py`: operações e regras de negócio da biblioteca.

## Decisões da Sprint 2

1. **Como a disponibilidade foi representada?**  
   Foi usado o atributo booleano `disponivel`: `True` significa disponível e `False` significa emprestado.

2. **Quem altera a disponibilidade?**  
   A classe `Livro`, por meio do método `emprestar()`, altera o próprio estado. Assim, a regra fica ligada ao objeto que possui essa informação.

3. **Por que Emprestimo é uma classe?**  
   Porque cada empréstimo guarda informações próprias: usuário, livro, data e status.

4. **Como Emprestimo se relaciona com Usuario e Livro?**  
   O objeto `Emprestimo` guarda referências aos objetos `Usuario` e `Livro` correspondentes.

5. **Onde está a regra que impede emprestar um livro indisponível?**  
   Na classe `Biblioteca`, no método `realizar_emprestimo()`. O método verifica a disponibilidade antes de criar o empréstimo.

6. **O que acontece quando livro ou usuário não existe?**  
   O sistema informa que não encontrou o cadastro e não cria o empréstimo.

7. **Por que essa estrutura foi escolhida?**  
   Os arquivos foram separados por responsabilidade, deixando cada classe mais simples de entender e manter.

## Testes manuais sugeridos
1. Cadastre um livro e um usuário e faça um empréstimo válido.
2. Liste os livros e confira que o livro aparece como emprestado.
3. Tente emprestar o mesmo livro novamente: a operação deve ser recusada.
4. Tente fazer empréstimo com ID de usuário inexistente.
5. Tente fazer empréstimo com ID de livro inexistente.
6. Liste os empréstimos e confira livro, usuário, data e status.

## Principais dificuldades
Uma dificuldade foi organizar a comunicação entre as classes `Biblioteca`, `Livro`, `Usuario` e `Emprestimo`, mantendo cada responsabilidade no lugar correto. Outra foi garantir que o livro só pudesse ser emprestado uma vez enquanto estivesse indisponível.

## Decisão de implementação sobre a qual fiquei em dúvida
A decisão foi definir onde validar a disponibilidade do livro. A validação ficou em `Biblioteca.realizar_emprestimo()`, porque a biblioteca coordena a operação de empréstimo e verifica os cadastros antes de criar o objeto `Emprestimo`.

# Projeto Biblioteca — Sprint 3

Sistema de biblioteca em Python, com programação orientada a objetos, empréstimos, devoluções e tratamento de erros. A base da Sprint 2 foi reconstruída neste projeto porque o código anterior não foi disponibilizado.

| Opção | Funcionalidade |
|---|---|
| 1 | Cadastrar livro |
| 2 | Listar livros |
| 3 | Consultar livro |
| 4 | Cadastrar usuário |
| 5 | Listar usuários |
| 6 | Realizar empréstimo |
| 7 | Listar empréstimos |
| 8 | Devolver livro por ID |
| 0 | Sair |

## Organização dos arquivos

- `livro.py`: classe Livro, com identificador, título, autor e disponibilidade.
- `usuario.py`: classe Usuario, com identificador e nome.
- `emprestimo.py`: classe Emprestimo, relacionando usuário e livro, datas e status.
- `biblioteca.py`: classe Biblioteca, que gerencia os cadastros, o histórico e as operações.
- `main.py`: menu, entradas, exibição de resultados e tratamento de exceções.
- `registro_testes.txt`: saída real do terminal durante a execução dos seis cenários e verificações adicionais.
- `ENTREGA_GITHUB.md`: orientações para publicação e entrega.
- `.git`: repositório local com master, sprint-3 e commits de desenvolvimento.

Os dados são mantidos na memória durante a execução, sem banco de dados ou arquivos JSON. Ao encerrar o programa os cadastros e empréstimos são descartados, conforme o escopo da atividade.

## Decisões da Sprint 3

**1. Como o sistema identifica o empréstimo que deve ser devolvido?**

A Biblioteca consulta o livro pelo ID e percorre sua lista de empréstimos. Ela procura um registro ligado ao mesmo ID e cujo status seja Ativo. Assim, antigos empréstimos devolvidos não são confundidos com um novo empréstimo.

**2. O que muda no objeto Emprestimo? E no objeto Livro?**

O método devolver() de Emprestimo muda o status para Devolvido e registra a data atual com date.today(). O método devolver() de Livro altera disponivel para True.

**3. Por que não remover o empréstimo do histórico?**

Porque o registro permite saber quem pegou o livro, quando o empréstimo aconteceu e quando foi devolvido. Apagar o registro perderia essas informações.

**4. Em qual classe está cada responsabilidade e por quê?**

Biblioteca coordena a operação, localiza o empréstimo e chama os dois métodos de devolução. Emprestimo controla seu próprio status e suas datas. Livro controla sua disponibilidade. O menu em main.py apenas recebe dados e mostra mensagens. Essa divisão evita concentrar as regras na interface.

**5. Quando utilizo raise e onde trato a exceção?**

Uso raise ValueError nas classes quando uma regra é violada, por exemplo, livro inexistente, livro indisponível, ausência de empréstimo ativo ou cadastro duplicado. Em main.py, try/except ValueError captura esses erros e exibe uma mensagem clara. Entradas de ID não numéricas também são tratadas.

**6. O que acontece depois de uma tentativa inválida?**

A operação é interrompida antes de alterar o estado do empréstimo ou do livro, e o menu volta a ser apresentado. O usuário pode escolher outra opção sem reiniciar o sistema.

## Fluxo da devolução

```text
Menu (opção 8) -> Biblioteca.localizar_emprestimo_ativo(ID)
             -> Emprestimo.devolver() -> status e data
             -> Livro.devolver() -> disponível
             -> Mensagem de sucesso
```

Em caso de erro, a exceção retorna ao menu, que mostra o motivo e continua funcionando.

## Dificuldades e decisão técnica

O principal desafio técnico é manter o estado dos dois objetos consistente: um empréstimo devolvido deve corresponder a um livro disponível. Também é necessário localizar apenas empréstimos ativos, pois um livro pode ter vários empréstimos antigos. A decisão adotada foi centralizar a coordenação na Biblioteca, validando antes de alterar os objetos.

Os seis cenários passaram na execução registrada. Como o código anterior da Sprint 2 não foi enviado, esta entrega utiliza uma base reconstruída. Se houver um repositório anterior, as mudanças precisam ser integradas nele.

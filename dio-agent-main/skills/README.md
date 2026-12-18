# Skills do DIO Agent

## O que é uma skill

Uma **skill** é um guia passo a passo que ensina o agente a executar uma tarefa específica bem feita. Em vez de deixar o agente improvisar, a skill dá um processo claro a seguir.

Cada skill fica em uma pasta com um arquivo `SKILL.md`. Neste repositório, o `AGENTS.md` orienta o agente a abrir e seguir a skill pertinente. O carregamento automático e a descoberta de skills também dependem dos recursos do harness utilizado.

## Como o agente usa as skills

O estudante não precisa necessariamente chamar uma skill pelo nome. Basta conversar de forma natural. O agente identifica a necessidade e, seguindo as instruções de `AGENTS.md`, consulta o `SKILL.md` correspondente.

## Skills disponíveis

| Skill | Para que serve | Exemplo de pedido do estudante |
|-------|----------------|--------------------------------|
| [study-plan](study-plan/SKILL.md) | Montar um plano de estudos organizado | "Quero ser dev back-end, por onde começo?" |
| [unblock-challenge](unblock-challenge/SKILL.md) | Destravar um desafio sem entregar a resposta | "Travei nesse desafio, me ajuda?" |
| [explain-concept](explain-concept/SKILL.md) | Explicar um conceito de forma didática | "Não entendi o que é uma API." |
| [web-search](web-search/SKILL.md) | Fundamentar respostas com busca atual e fontes citadas | "Qual a versão estável do Node hoje?" |
| [portfolio-review](portfolio-review/SKILL.md) | Revisar portfólio e projetos com foco em evolução profissional | "Revise meu GitHub para esta vaga." |
| [vulnerability-analysis](vulnerability-analysis/SKILL.md) | Conduzir análise de segurança, avaliar riscos e orientar correções | "Analise este código do meu laboratório." |

A skill `vulnerability-analysis` é a especialização GuardAI. Ela complementa, sem substituir, as skills educacionais originais. Para análises de segurança, o agente deve ler o `SKILL.md` e respeitar as regras de autorização definidas em `AGENTS.md`.

## Como criar uma nova skill

1. Crie uma pasta dentro de `skills/` com um nome curto em inglês.
2. Adicione um arquivo `SKILL.md` com o cabeçalho `name` e `description`, além do processo que o agente deve seguir.
3. Adicione a skill à tabela de `AGENTS.md` para o agente saber quando utilizá-la.
4. Atualize esta tabela e crie um `README.md` para explicar a skill às pessoas.

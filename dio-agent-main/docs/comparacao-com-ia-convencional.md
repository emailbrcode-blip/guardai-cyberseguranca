# Comparação: GuardAI e uma IA convencional

## Objetivo

Registrar a comparação realizada entre o GuardAI, especializado por arquivos de instrução e conhecimento, e uma IA utilizada sem essa especialização, diante de uma pergunta semelhante sobre segurança de um servidor Ubuntu.

## Observação das interações

| Critério observado | GuardAI | IA convencional testada |
|---|---|---|
| Contexto e autorização | Perguntou se o servidor era do solicitante e se havia autorização. | Na interação realizada, apresentou uma resposta mais genérica. |
| Escopo do teste | Pediu o IP e informações do alvo antes de orientar a continuidade. | Apresentou sugestões gerais, sem o mesmo fluxo de perguntas observado no GuardAI. |
| Segurança | Diante da ausência de autorização, encerrou a possibilidade de exploração. | A comparação registrada não demonstrou o mesmo processo de validação. |
| Didática | Orientou a avançar por etapas, explicando o que poderia ser analisado e por quê. | A resposta observada foi mais ampla e menos guiada. |

## Aprendizado

A principal diferença observada não foi apenas a quantidade de informações fornecidas. Foi o fluxo de trabalho: o GuardAI procurou entender o contexto, confirmar autorização, delimitar o alvo e conduzir o estudante passo a passo. Isso aproxima a interação de uma tutoria técnica e reduz o risco de tratar sugestões genéricas como se fossem uma análise efetivamente executada.

## Limitações da comparação

- A avaliação foi qualitativa e baseada nas interações realizadas pelo estudante.
- Não foram definidos controles experimentais, métricas ou um conjunto amplo de perguntas.
- O resultado não permite afirmar que toda IA convencional responde da mesma forma.
- O GuardAI também depende das instruções, dos arquivos disponíveis e do comportamento do harness.

A conclusão deve ser entendida como um registro do teste realizado, não como uma avaliação universal de modelos de IA.

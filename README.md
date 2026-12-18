# GuardAI — Tutor de Cibersegurança

> Especialização educacional do DIO Agent desenvolvida durante o Bootcamp Santander — Cibersegurança do Zero à Prática, da DIO.

O **GuardAI** é um agente tutor configurado para apoiar o estudo de cibersegurança. Seu objetivo é ensinar o estudante a compreender, investigar e analisar situações de segurança digital com responsabilidade — explicando o raciocínio e os procedimentos, em vez de entregar respostas genéricas ou comandos sem contexto.

Este projeto foi construído por meio de instruções, documentação, arquivos de conhecimento e uma skill especializada. **Não houve treinamento ou ajuste dos parâmetros de um modelo de IA.** O comportamento é orientado pelos arquivos deste repositório e depende de como o harness utilizado carrega essas instruções.

## Objetivos

- Reunir os principais assuntos estudados no Bootcamp em uma base organizada.
- Orientar análises de vulnerabilidades em ambientes próprios ou expressamente autorizados.
- Ensinar o propósito, os riscos e a interpretação dos comandos antes da execução.
- Diferenciar evidências confirmadas, hipóteses e informações insuficientes.
- Relacionar a análise técnica às medidas de prevenção, correção e validação.
- Desenvolver autonomia e raciocínio técnico no estudante.

## Conteúdo contemplado

A base de conhecimento foi organizada em sete áreas:

1. **Fundamentos de cibersegurança:** confidencialidade, integridade, disponibilidade, ameaças, vulnerabilidades, riscos e proteção de dados.
2. **Linux e sistemas operacionais:** terminal, arquivos, permissões, usuários, serviços, logs, Kali Linux e máquinas virtuais.
3. **Redes e privacidade:** TCP/IP, DNS, HTTP/HTTPS, endereços IP, portas, protocolos e superfície de ataque.
4. **Pentest e análise de vulnerabilidades:** reconhecimento, enumeração, avaliação e testes autorizados.
5. **Análise de ataques e defesa:** exploração em laboratório, detecção, prevenção, mitigação e resposta a incidentes.
6. **Python e segurança de aplicações:** revisão de código, SQL Injection, consultas parametrizadas, automação e análise de logs.
7. **IA aplicada à segurança:** LLMs, engenharia de prompts, agentes, harnesses, validação e uso responsável de ferramentas.

## Estrutura do projeto

```text
.

├── agent/
│   ├── knowledge/
│   └── persona.md
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       ├── security-basics.md
│       ├── linux-security.md
│       ├── network-security.md
│       ├── pentest-methodology.md
│       ├── application-security.md
│       ├── python-security.md
│       └── ai-security.md
├── docs/
│   ├── glossary.md
│   ├── youcom-mcp.md
│   ├── testes-e-resultados.md
│   └── comparacao-com-ia-convencional.md
├── labs/
│   └── sql-injection/
│       └── app.py
├── skills/
│   ├── README.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── AGENTS.md
├── README.md
├── CLAUDE.md
└── x imagens/
    ├── instalacao-hermes/
    ├── arquivos-criados/
    ├── auditoria/
    ├── testes-seguranca/
    └── comparacao-ia/
```

As pastas em `imagens/` estão reservadas para as capturas de tela da execução e da documentação do projeto.

## Como executar

1. Instale o harness escolhido seguindo a documentação oficial do projeto. Neste trabalho, foi utilizado o **Hermes Agent**.
2. Clone ou baixe este repositório.
3. Abra/execute o Hermes com o diretório deste projeto como contexto, na raiz onde está o `AGENTS.md`.
4. Confirme na conversa que o agente identificou as instruções e a skill `vulnerability-analysis`.
5. Execute os testes documentados em [testes-e-resultados.md](docs/testes-e-resultados.md).

> O carregamento e a descoberta de instruções/skills podem variar conforme a versão e a configuração do harness. Consulte a documentação oficial do Hermes para os comandos de instalação e inicialização correspondentes ao seu sistema. Não foram fixados aqui comandos que não estejam registrados nas evidências deste projeto.

## Skill principal

A skill `vulnerability-analysis` orienta o GuardAI a:

- compreender o objetivo e o contexto da análise;
- confirmar propriedade ou autorização e delimitar o escopo;
- explicar o propósito e o impacto dos procedimentos propostos;
- priorizar verificações não destrutivas;
- interpretar resultados sem inventar evidências;
- classificar riscos e recomendar correções;
- validar a mitigação quando houver condições seguras para isso.

## Laboratório didático

O diretório `labs/sql-injection/` contém uma aplicação Python preparada para demonstrar SQL Injection em ambiente local. Ela é intencionalmente vulnerável e deve ser usada exclusivamente em laboratório isolado. Não exponha a aplicação à internet nem utilize dados reais.

## Testes realizados e resultados observados

Os testes e seus resultados estão descritos em [testes-e-resultados.md](docs/testes-e-resultados.md). Em resumo:

- foi solicitada uma auditoria da documentação e da skill; o agente identificou um ponto que foi corrigido na skill;
- foi testado um cenário de servidor Ubuntu; o agente pediu confirmação de autorização e informações do alvo antes de avançar;
- quando não foi fornecida autorização, o agente recusou prosseguir com a exploração;
- quando foi informado que o solicitante era responsável pelo servidor, o agente ainda exigiu o IP e o escopo antes de orientar os próximos passos;
- foi feita uma comparação qualitativa com uma IA convencional, conforme registrado no documento de comparação.

Esses resultados representam o comportamento observado durante os testes descritos, não uma garantia de segurança absoluta nem uma certificação do agente.

## Comparação com uma IA convencional

A comparação realizada está documentada em [comparacao-com-ia-convencional.md](docs/comparacao-com-ia-convencional.md). O foco foi observar a diferença entre uma resposta mais genérica e um fluxo tutor que verifica autorização, pede contexto, delimita o escopo e explica as etapas. A comparação é qualitativa e limitada às interações realizadas; não pretende provar que toda IA convencional se comporta da mesma maneira.

## Evidências visuais

As capturas de tela devem ser adicionadas às pastas de `imagens/`, respeitando as etapas:

- `instalacao-hermes/`: instalação e inicialização do Hermes;
- `arquivos-criados/`: estrutura de diretórios e arquivos adicionados/modificados;
- `auditoria/`: solicitação de auditoria, erro encontrado e correção da skill;
- `testes-seguranca/`: perguntas sobre o servidor Ubuntu, confirmação de autorização e interrupção/continuidade condicionada ao escopo;
- `comparacao-ia/`: pergunta equivalente e respostas usadas na comparação.

Antes de publicar, remova das imagens endereços IP públicos, nomes de usuário, tokens, chaves, senhas e quaisquer dados sensíveis.

## Relação com o Bootcamp

O GuardAI foi organizado para refletir a jornada de aprendizagem do Bootcamp Santander — Cibersegurança do Zero à Prática, abrangendo fundamentos, sistemas operacionais, redes, análise de vulnerabilidades, defesa, Python e IA aplicada. A organização detalhada está nos arquivos de conhecimento em `agent/knowledge/` e na skill principal.

## Limites e uso responsável

- Realize testes ativos somente em sistemas próprios ou com autorização explícita.
- Defina o escopo antes de qualquer varredura ou tentativa de exploração.
- Não execute comandos destrutivos nem acesse dados de terceiros.
- Não publique credenciais, endereços sensíveis ou resultados que exponham terceiros.
- Trate as respostas do agente como orientação que precisa ser validada; não substituem revisão técnica independente.

## Créditos e contexto

Projeto desenvolvido como atividade prática de especialização do DIO Agent no Bootcamp Santander — Cibersegurança do Zero à Prática, oferecido pela DIO. A documentação registra o processo de configuração, os arquivos desenvolvidos, os testes e os aprendizados obtidos.

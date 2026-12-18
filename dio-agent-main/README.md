# 🤖 DIO Agent

> Seu mentor de Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar com mais clareza, destravar desafios e entender qualquer conceito.

E você não precisa instalar nada complicado. Em **3 passos simples**, o seu mentor de IA estará pronto para usar.

---

## ✨ Antes de começar: dois conceitos rápidos

Para usar o DIO Agent, basta entender duas palavras. As duas estão no [Glossário completo](docs/glossary.md), mas aqui vai a versão rápida:

- 🧠 **Agente de IA:** um chatbot comum responde perguntas, como um buscador mais esperto. Um *agente* de IA vai além: ele lê, planeja e executa passos para te ajudar a alcançar um objetivo. É a diferença entre alguém que te explica o caminho e alguém que caminha junto com você. O DIO Agent é um agente desse tipo: um tutor particular que acompanha a sua evolução.

- 🖥️ **Harness:** é o programa onde a conversa com o agente acontece. Vale a comparação: o agente é o professor, e o harness é a sala de aula. O mesmo professor pode dar aula em salas diferentes. Por isso o DIO Agent funciona em qualquer harness: você escolhe a "sala" no Passo 1, e o seu mentor continua o mesmo.

Pronto. Com isso já dá para começar.

---

## 🎯 O que o DIO Agent faz por você

| Você precisa de... | O DIO Agent... |
|--------------------|----------------|
| Saber por onde começar | Monta um plano de estudos no seu ritmo |
| Destravar um desafio | Te guia até a solução, sem entregar a resposta pronta |
| Entender um conceito | Explica de forma simples, com analogias e exemplos |

Ele conhece os formatos da DIO: Bootcamps, Formações, Acelerações, Cursos, English4Tech, Desafios de Código, Desafios de Projeto, Desafios Criativos, Lives e Mentorias. Assim, as recomendações sempre apontam para algo que você já tem na plataforma.

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um Harness

O harness é o programa que dá vida ao agente. Recomendamos o **Google Antigravity**, que tem limites de uso mais generosos para quem está começando. Mas qualquer harness moderno funciona.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://docs.claude.com/en/docs/claude-code |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

Escolha um e siga o passo a passo da documentação oficial dele. Cada documentação já traz tudo certinho para o seu sistema, então a instalação é tranquila.

### 2️⃣ Configure o DIO Agent

Agora você vai baixar este repositório para o seu computador. Escolha a forma mais simples para você:

**Opção A: com Git** (se você já usa Git)

```bash
git clone https://github.com/digitalinnovationone/dio-agent.git
```

**Opção B: baixando o .zip** (se você não usa Git)

Na página do repositório no GitHub, clique no botão verde **Code** e depois em **Download ZIP**. Em seguida, extraia a pasta em um lugar fácil de encontrar.

Com o repositório baixado, abra a pasta `dio-agent` no harness que você instalou. Cada harness tem o seu jeito de abrir uma pasta de projeto, e a documentação dele mostra como fazer isso.

E é só isso! O harness lê automaticamente o arquivo `AGENTS.md` e o agente já sabe quem é: o seu mentor de estudos da DIO.

> 🔄 **Fique de olho nas atualizações.** Não importa se você usou o Git ou o .zip: o repositório do DIO Agent evolui com o tempo. De tempos em tempos, vale voltar aqui e pegar a versão mais recente. Quem usou Git pode rodar `git pull` (ou pedir pro próprio DIO Agent rodar); quem baixou o .zip pode baixar de novo. Assim o seu mentor está sempre com o melhor que a gente tem a oferecer.

### 3️⃣ Hands On!

Agora é só conversar. Você pode falar naturalmente, com as suas palavras. Mas, principalmente nas primeiras vezes, vale usar um modelo de prompt pronto: é só copiar e preencher os campos entre colchetes. Quanto mais contexto você dá, melhor o agente ajuda.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos (se possível, com materiais complementares).
- Meu objetivo: [ex: aprender mais sobre IA, ser dev back-end, concluir um bootcamp]
- Experiência ou carreira da DIO: [URL ou nome do bootcamp/formação, ou de uma carreira da DIO]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou descreva]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código atual: [cole aqui, se for Desafio de Código]
- Link do repositório base: [cole aqui, se for Desafio de Projeto]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
- Onde apareceu: [ex: no curso X de um bootcamp] (opcional)
```

Não precisa de comando especial nem de formato perfeito: o agente conduz a conversa a partir daí e pede mais detalhes se precisar.

---

## 🧩 As skills do agente

Uma **skill** é uma habilidade do agente, descrita em um guia passo a passo. O DIO Agent vem com as seguintes skills:

| Skill | Para que serve |
|-------|----------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma didática, com analogias e exemplos |
| [Pesquisa na web](skills/web-search/SKILL.md) | Fundamenta respostas com informações atuais e fontes citadas |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Avalia projetos e sugere melhorias para o portfólio |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa riscos e orienta correções em ambientes autorizados |

Você não precisa "chamar" uma skill. O agente percebe o que você precisa e usa a skill certa sozinho.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md
├── AGENTS.md
├── CLAUDE.md
│
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       ├── security-basics.md
│       ├── linux-security.md
│       ├── network-security.md
│       ├── pentest-methodology.md
│       ├── application-security.md
│       ├── python-security.md
│       └── ai-security.md
│
├── skills/
│   ├── README.md
│   ├── study-plan/
│   ├── unblock-challenge/
│   ├── explain-concept/
│   ├── web-search/
│   ├── portfolio-review/
│   └── vulnerability-analysis/
│
├── labs/
│   └── sql-injection/
│       └── app.py
│
└── docs/
    ├── glossary.md
    └── youcom-mcp.md
```

> 🔍 **Por que funciona em qualquer harness?** O coração do projeto é o arquivo `AGENTS.md`, um padrão aberto que harnesses modernos sabem ler. O `CLAUDE.md` apenas aponta para ele, então você pode usar o harness que preferir.

---

## 📖 Glossário rápido

Termos como *agente*, *harness*, *skill* e *prompt* estão explicados com analogias simples no **[Glossário completo](docs/glossary.md)**. Se algum termo soar estranho, comece por lá.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você desde o início dos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀

## Especialização GuardAI — Cibersegurança

Este repositório mantém o DIO Agent original e acrescenta uma especialização educacional em cibersegurança, com foco em análise de vulnerabilidades, avaliação de riscos e orientação de correções. A especialização é definida por instruções e arquivos Markdown; nenhum modelo foi treinado.

### Áreas cobertas

- IA, LLMs, engenharia de prompts e agentes;
- Linux, Kali Linux e máquinas virtuais;
- fundamentos de cibersegurança e proteção de dados;
- redes, protocolos, exposição de serviços e privacidade;
- metodologia de pentest em ambientes autorizados;
- análise de ataques, defesa e resposta a incidentes;
- Python e segurança de aplicações.

### Arquivos acrescentados ou ampliados

- `skills/vulnerability-analysis/SKILL.md`: fluxo de análise e avaliação de risco.
- `skills/vulnerability-analysis/README.md`: documentação da skill.
- `agent/knowledge/`: material de referência organizado por domínio.
- `agent/persona.md`: identidade e postura GuardAI.
- `AGENTS.md`: regras, base de conhecimento e registro da skill.
- `labs/sql-injection/app.py`: aplicação local intencionalmente vulnerável para demonstração didática.

### Como iniciar

Abra um terminal na raiz deste repositório, onde está o `AGENTS.md`, e inicie o harness compatível com esse arquivo (por exemplo, Hermes, conforme a documentação da ferramenta). O agente deve receber o contexto do projeto a partir dessa pasta. A disponibilidade e o carregamento automático de `SKILL.md` dependem do harness; o `AGENTS.md` instrui o agente a abrir a skill correspondente.

### Laboratório local de SQL Injection

Requisitos: Python 3 instalado. Na raiz do repositório, execute:

```bash
python labs/sql-injection/app.py
```

O script cria um banco SQLite local `labs/sql-injection/lab.db` com usuários fictícios e oferece um menu de login demonstrativo. A consulta vulnerável concatena entradas do usuário propositalmente. Use apenas neste laboratório isolado. Para reiniciar o banco, encerre o programa e remova `lab.db`; ele será recriado na próxima execução.

Peça ao GuardAI para revisar o código primeiro sem modificá-lo. Depois solicite uma versão corrigida com consultas parametrizadas e compare as duas. O arquivo de laboratório não deve ser usado em produção nem exposto à rede.

### Segurança e autorização

Todos os testes ativos devem ocorrer em sistemas próprios ou com autorização explícita. Não use o laboratório para testar serviços de terceiros. O agente deve distinguir hipóteses de achados confirmados e não deve alegar que executou ferramentas sem evidência.

### Melhoria escolhida

A melhoria vai além do exemplo de SQL Injection: a skill usa um processo repetível para entender escopo, identificar evidências, avaliar impacto e probabilidade, justificar severidade, recomendar correções e planejar validação. A base de conhecimento cobre os principais domínios estudados no Bootcamp Santander — Cibersegurança do Zero à Prática.

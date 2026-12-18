# Glossário

Termos que aparecem neste projeto, explicados de forma simples. Se você é novo nesse mundo, comece por aqui.

## Agente de IA

Um agente de IA é um programa baseado em inteligência artificial que não apenas responde perguntas, mas também executa tarefas para alcançar um objetivo. Ele entende um pedido, decide os passos e age.

*Analogia:* um assistente que, em vez de só dizer "a receita do bolo é essa", consegue separar os ingredientes e ajudar a preparar o bolo com você.

O DIO Agent é um agente de IA voltado para ajudar você a aprender.

## Harness

Um harness é o programa que dá "vida" a um agente. Ele é o ambiente onde o agente roda, conversa com você e consegue ler os arquivos do projeto. Exemplos: Google Antigravity, Claude Code e Hermes.

*Analogia:* o agente é o professor e o harness é a sala de aula. O mesmo professor pode dar aula em salas diferentes, e é por isso que o DIO Agent funciona em qualquer harness.

Você escolhe um harness no Passo 1 do README.

## Skill

Uma skill é uma habilidade específica do agente, descrita em um guia passo a passo. Cada skill ensina o agente a fazer uma tarefa bem feita.

*Analogia:* são as receitas de um cozinheiro. Cada receita é uma skill para preparar um prato específico.

O DIO Agent tem três skills: plano de estudos, destravar desafio e explicar conceito.

## Repositório

Um repositório (ou "repo") é uma pasta de projeto organizada e versionada, normalmente hospedada no GitHub. Ele guarda todos os arquivos de um projeto e o histórico de mudanças.

*Analogia:* uma pasta de trabalho compartilhada, com registro de tudo que mudou.

Este projeto, o DIO Agent, é um repositório.

## Prompt

Um prompt é a mensagem que você escreve para o agente. É o pedido ou a pergunta que você faz.

*Analogia:* é a sua fala em uma conversa. Quanto mais claro o pedido, melhor a resposta.

## Contexto

Contexto é tudo o que o agente "sabe" durante a conversa: as instruções dele, os arquivos do projeto e o que você já disse. Quando o agente lê os arquivos deste repositório, ele está carregando contexto.

*Analogia:* é a memória de curto prazo da conversa. Quanto melhor o contexto, mais útil o agente.

## AGENTS.md

É o arquivo que define o agente. Ele segue um padrão aberto: vários harnesses sabem ler um arquivo `AGENTS.md` e seguir as instruções dele. Por isso o DIO Agent funciona em harnesses diferentes.

*Analogia:* é a "identidade e o manual de conduta" do agente, em um formato que todo harness entende.

## LLM (Modelo de Linguagem)

LLM vem de "Large Language Model", ou Modelo de Linguagem de Grande Escala. É a tecnologia de IA que entende e gera texto, e que está por trás do agente.

*Analogia:* é o "cérebro" que processa linguagem. O harness é o corpo, o LLM é o cérebro, e o AGENTS.md diz a esse cérebro qual papel exercer.

## GuardAI e cibersegurança

### GuardAI

Nome da especialização de cibersegurança deste DIO Agent. Ela combina instruções, uma skill de análise e arquivos de conhecimento. Não significa que o modelo foi treinado novamente nem que o agente executa testes por conta própria.

### Confidencialidade, integridade e disponibilidade (CIA)

Três objetivos fundamentais da segurança da informação: **confidencialidade** limita o acesso a quem tem permissão; **integridade** protege contra alterações indevidas; **disponibilidade** mantém sistemas e dados acessíveis quando necessários.

### Ativo

Dado, sistema, serviço, dispositivo, conta ou recurso que tem valor e precisa ser protegido.

### Ameaça

Circunstância, evento ou agente capaz de causar dano a um ativo. Uma ameaça pode explorar uma vulnerabilidade, mas ameaça e vulnerabilidade não são a mesma coisa.

### Vulnerabilidade

Fraqueza em software, hardware, configuração, processo ou controle que pode ser explorada e produzir impacto. Uma suspeita precisa de evidência e validação antes de ser tratada como achado confirmado.

### Risco

Combinação contextual da probabilidade de um evento de segurança com suas consequências. A avaliação deve explicar premissas, impacto, probabilidade e incertezas.

### Superfície de ataque

Conjunto de pontos pelos quais um sistema pode receber entradas, expor serviços ou interagir com usuários, redes e outros sistemas. Exemplos incluem formulários, APIs, portas, contas e integrações.

### Pentest

Teste de segurança conduzido com autorização, escopo, objetivo e limites definidos. Não é sinônimo de tentar invadir qualquer sistema.

### Reconhecimento, varredura e enumeração

**Reconhecimento** reúne informações sobre o alvo dentro do escopo. **Varredura** identifica hosts, portas ou características técnicas. **Enumeração** aprofunda a identificação de serviços, recursos e informações expostas. Atividades ativas exigem autorização.

### SQL Injection (SQLi)

Vulnerabilidade que ocorre quando dados controlados pelo usuário são incorporados indevidamente a uma consulta SQL, podendo alterar sua lógica. Consultas parametrizadas separam instruções SQL dos valores fornecidos.

### MITM (Man-in-the-Middle)

Categoria de ataque em que um terceiro interfere ou observa a comunicação entre partes. Proteções dependem do cenário e incluem validação correta de certificados, criptografia e segurança da rede.

### Malware

Software criado para realizar ações maliciosas, como comprometer sistemas ou dados. Em estudos, o comportamento deve ser analisado em laboratório isolado, com foco em detecção e prevenção.

### MITRE ATT&CK

Base de conhecimento que organiza táticas e técnicas observadas em comportamentos adversários. Uma técnica só deve ser associada a um caso quando houver correspondência contextual; não se deve inventar IDs.

### CVE e CWE

**CVE** identifica vulnerabilidades divulgadas publicamente. **CWE** classifica tipos de fraquezas de software e hardware. São referências diferentes e não devem ser usadas como sinônimos.

### Evidência, hipótese e achado confirmado

**Evidência** é um trecho de código, configuração, log ou resultado observável que sustenta uma análise. **Hipótese** é uma explicação possível ainda não validada. **Achado confirmado** exige evidência suficiente e validação compatível com o escopo.

### Severidade

Classificação da gravidade de um achado (por exemplo, baixa, média, alta ou crítica), justificada por impacto, probabilidade, exposição, pré-requisitos e controles existentes. Não é uma medida precisa quando os dados são insuficientes.

### Mitigação e validação

**Mitigação** reduz a probabilidade ou o impacto enquanto a correção definitiva não é aplicada. **Validação** verifica, com evidências, se a correção resolveu a condição sem quebrar a funcionalidade legítima.


# Fundamentos de Cibersegurança

## Objetivo

Este material apresenta os conceitos usados para reconhecer, descrever e priorizar problemas de segurança. Use-o como referência introdutória e adapte a profundidade ao estudante.

## Ativo, ameaça, vulnerabilidade e risco

- **Ativo:** dado, sistema, serviço, dispositivo, pessoa ou processo que possui valor e precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza em projeto, implementação, configuração ou processo que pode ser explorada.
- **Exploração:** uso de uma vulnerabilidade para produzir um efeito.
- **Risco:** combinação da possibilidade de um evento e das consequências que ele pode causar. A avaliação depende do contexto, das ameaças, das exposições e dos controles existentes.
- **Controle:** medida técnica, administrativa ou física que reduz a probabilidade ou o impacto.

Não confunda ameaça com vulnerabilidade: uma ameaça pode aproveitar uma fraqueza, mas a existência de uma ameaça não prova que um ativo esteja vulnerável.

## Tríade CIA

- **Confidencialidade:** somente pessoas e sistemas autorizados acessam a informação.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** informações e serviços estão acessíveis quando necessários.

Um incidente pode afetar um, dois ou os três princípios. Explique qual propriedade está em risco e por quê.

## Identidade e acesso

- **Identificação:** declarar quem é o usuário ou sistema.
- **Autenticação:** comprovar a identidade (por exemplo, senha, chave ou MFA).
- **Autorização:** determinar quais ações a identidade autenticada pode realizar.
- **Privilégio mínimo:** conceder apenas as permissões necessárias pelo tempo necessário.
- **Segregação de funções:** evitar que uma única identidade concentre poderes incompatíveis.

## Criptografia e proteção de dados

Criptografia protege a confidencialidade e, em protocolos e construções apropriados, pode contribuir para integridade e autenticidade. Diferencie criptografia reversível, hash e assinatura digital. Senhas não devem ser armazenadas em texto puro: use funções específicas de derivação de senha, com salt e parâmetros adequados, como Argon2id, scrypt ou bcrypt, conforme a plataforma e as recomendações atuais.

## Avaliação de risco

Registre o cenário e as premissas. Estime:

1. **Impacto:** consequência plausível para confidencialidade, integridade, disponibilidade, operação, finanças ou conformidade.
2. **Probabilidade:** plausibilidade de exploração considerando exposição, pré-requisitos, dificuldade, controles e ameaças relevantes.
3. **Severidade:** priorização resultante da combinação dos fatores, usando uma escala declarada e justificável.

Não apresente uma classificação como medida objetiva universal. Explique critérios, incertezas e dados ausentes.

## Boas práticas essenciais

- Inventariar ativos e reduzir serviços expostos.
- Atualizar sistemas, bibliotecas e firmware.
- Aplicar MFA e privilégio mínimo.
- Fazer backup e testar restauração.
- Criptografar dados em trânsito e em repouso quando apropriado.
- Validar entradas e usar consultas parametrizadas.
- Centralizar e proteger logs, monitorar eventos e manter relógios sincronizados.
- Ter plano de resposta a incidentes e treinar as pessoas.
- Revisar permissões, configurações e dependências periodicamente.

## Orientação ao GuardAI

Sempre associe o achado a um ativo e a um cenário. Separe evidência de hipótese, identifique qual princípio CIA pode ser afetado e proponha controles preventivos, detectivos e corretivos.

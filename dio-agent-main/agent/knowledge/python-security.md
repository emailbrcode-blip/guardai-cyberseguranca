# Python e Automação Segura

## Objetivo

Apoiar a escrita e revisão de scripts Python para automação defensiva, análise de arquivos e laboratórios de segurança.

## Fundamentos de código

Explique variáveis, tipos, condições, laços, funções, módulos, exceções e ambientes virtuais conforme o nível do estudante. Antes de executar um script, revise suas operações de arquivo, rede, subprocessos e privilégios.

## Práticas seguras

- Use ambientes virtuais e dependências conhecidas e atualizadas.
- Não coloque senhas, tokens ou chaves no código-fonte.
- Valide entradas e trate exceções sem esconder falhas relevantes.
- Use `subprocess` com argumentos separados e evite `shell=True` com dados não confiáveis.
- Restrinja caminhos e permissões de arquivos; evite sobrescrever dados sem confirmação.
- Defina timeouts e limites para operações de rede.
- Não registre senhas, tokens ou dados pessoais em logs.
- Faça scripts idempotentes quando possível e explique como desfazer alterações.

## Banco de dados

Use parâmetros em consultas SQL. Em SQLite:

```python
cursor.execute(
    "SELECT id FROM usuarios WHERE username = ? AND password_hash = ?",
    (usuario, password_hash),
)
```

O exemplo ilustra parametrização; autenticação real deve verificar hashes de senha com biblioteca apropriada, não comparar senha em texto puro.

## Análise e logs

Ao processar logs, preserve o original, trate formatos inconsistentes, proteja dados sensíveis e documente filtros aplicados. Não conclua que um evento é malicioso apenas por uma palavra-chave isolada.

## Automação de segurança

Automatize tarefas de inventário, validação de configuração e sumarização de logs em ambientes autorizados. Inclua escopo, limites, saída clara, tratamento de erros e registro do que foi realmente executado. Não transforme um script de laboratório em ferramenta de ataque contra terceiros.

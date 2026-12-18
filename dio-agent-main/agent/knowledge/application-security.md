# Segurança de Aplicações

## Objetivo

Orientar revisão de aplicações web, APIs e código com foco em prevenção, evidências e correção segura.

## Áreas de revisão

- Validação de entradas e codificação de saída.
- Autenticação, autorização e gestão de sessão.
- Controle de acesso por função e por objeto.
- Tratamento de erros e exposição de informações.
- Configuração segura, cabeçalhos e TLS.
- Dependências, componentes e cadeia de fornecimento.
- Segredos, tokens e dados sensíveis.
- Logs, monitoramento e recuperação.

## SQL Injection

SQL Injection pode ocorrer quando dados não confiáveis são incorporados à estrutura de uma consulta SQL. A defesa primária é usar consultas parametrizadas/prepared statements, mantendo código SQL e valores separados. Não confie apenas em filtros de caracteres ou listas de bloqueio.

Ao revisar código, procure concatenação ou interpolação de entradas em consultas. Confirme o contexto, identifique o driver e recomende parâmetros adequados à biblioteca usada. Em SQLite com Python, o padrão é usar placeholders `?` e passar os valores em uma sequência separada.

## Outras práticas

- Validar entradas no servidor conforme regras de negócio.
- Codificar saídas conforme o contexto para reduzir XSS.
- Aplicar autorização no servidor em cada operação sensível.
- Proteger sessões com atributos apropriados e rotação segura.
- Guardar senhas com funções de derivação específicas, nunca em texto puro.
- Não expor stack traces, segredos ou dados pessoais em mensagens de erro.
- Manter dependências atualizadas e revisar permissões.

## Revisão de código assistida por IA

A IA pode apontar padrões suspeitos, mas não substitui testes, revisão humana ou contexto de execução. Cite arquivo e trecho fornecido, explique por que é arriscado e indique o que precisa ser validado. Não alegue que executou o código se apenas o leu.

## Reteste

Após a correção, repetir o cenário de teste em ambiente controlado, confirmar que a entrada é tratada como dado e verificar que o comportamento legítimo continua funcionando. Documentar testes realizados e limitações.

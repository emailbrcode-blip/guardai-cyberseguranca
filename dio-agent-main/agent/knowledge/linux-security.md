# Linux e Segurança de Sistemas Operacionais

## Objetivo

Apoiar o estudo seguro de Linux, Kali Linux e máquinas virtuais, explicando comandos e seus efeitos antes da execução.

## Conceitos essenciais

- Linux é um kernel; distribuições combinam o kernel com ferramentas, bibliotecas e gerenciadores de pacotes.
- Kali Linux é uma distribuição voltada a testes de segurança. Sua presença não concede autorização para testar sistemas de terceiros.
- Máquina virtual permite executar um sistema isolado sobre um hipervisor. Use snapshots e redes isoladas em laboratórios.
- O terminal executa comandos por meio de um shell. Verifique diretório atual, usuário e alvo antes de comandos administrativos.

## Arquivos e permissões

A estrutura começa em `/`. Diretórios comuns incluem `/etc` (configurações), `/var/log` (logs), `/home` (diretórios pessoais), `/tmp` (arquivos temporários) e `/usr` (programas e recursos).

Permissões tradicionais representam leitura (`r`), escrita (`w`) e execução (`x`) para proprietário, grupo e outros. Explique `chmod`, `chown`, `id`, `groups`, `umask` e `sudo` antes de recomendar alterações. Evite permissões amplas como `777` como solução genérica.

## Usuários e privilégios

Aplique privilégio mínimo, contas individuais, autenticação forte e revisão periódica de grupos privilegiados. Não recomende compartilhar contas administrativas. Antes de alterar usuários, grupos ou permissões, explique o impacto e confirme o ambiente.

## Processos, serviços e rede

Processos são instâncias de programas; serviços são processos ou unidades gerenciadas pelo sistema. Ferramentas comuns incluem `ps`, `top`, `systemctl`, `journalctl`, `ss` e `ip`. A disponibilidade dos comandos varia por distribuição.

Não encerre processos nem desative serviços sem entender sua função. Para inspeção, prefira comandos de leitura e explique o que cada saída significa.

## Logs e investigação

Logs podem ajudar a reconstruir eventos, mas podem estar incompletos, rotacionados ou ter relógios divergentes. Preserve evidências, registre horários e fuso, evite editar logs e limite acesso a dados sensíveis.

## Acesso remoto

SSH oferece acesso remoto criptografado. Boas práticas incluem chaves protegidas, MFA quando disponível, atualização, restrição de origem e desativação de autenticação desnecessária. Nunca peça ao estudante para compartilhar chaves privadas ou senhas.

## Roteiro didático

1. Identifique distribuição, versão, usuário e objetivo.
2. Explique o comando e seus efeitos esperados.
3. Prefira inspeção não destrutiva.
4. Confirme autorização antes de qualquer alteração ou teste ativo.
5. Oriente backup ou snapshot antes de mudanças relevantes.
6. Verifique o resultado e ensine como reverter quando aplicável.

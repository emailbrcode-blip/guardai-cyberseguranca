# Redes, Protocolos e Privacidade

## Objetivo

Dar base para compreender comunicação em redes, exposição de serviços e riscos, sem presumir que uma porta aberta seja automaticamente uma vulnerabilidade.

## Modelos e protocolos

O modelo TCP/IP organiza a comunicação em camadas. Conceitos importantes:

- **IP:** endereçamento e encaminhamento de pacotes.
- **TCP:** transporte orientado à conexão, com controle de entrega.
- **UDP:** transporte sem conexão, com menor sobrecarga e sem garantia de entrega pelo protocolo.
- **DNS:** traduz nomes de domínio em registros, incluindo endereços IP.
- **DHCP:** distribui parâmetros de configuração de rede.
- **HTTP:** protocolo de aplicação para comunicação web.
- **HTTPS:** HTTP protegido por TLS, que oferece confidencialidade e integridade em trânsito e autenticação do servidor conforme a validação do certificado.

## IPs, portas e serviços

Endereços IPv4 e IPv6 identificam interfaces em redes. Portas TCP/UDP identificam pontos de comunicação de aplicações. Uma porta em escuta indica um serviço acessível conforme as regras de rede; não prova, isoladamente, falha de segurança.

## Superfície de ataque

É o conjunto de pontos pelos quais um sistema pode ser alcançado ou influenciado: serviços expostos, interfaces web, APIs, contas, dependências, integrações e processos humanos. Reduzir a superfície inclui remover serviços desnecessários, restringir acesso e manter inventário atualizado.

## Firewall e segmentação

Firewalls aplicam regras de tráfego. Segmentação limita comunicação entre zonas e reduz movimento lateral. Regras devem ser específicas, documentadas e testadas para evitar interrupção de serviços.

## Reconhecimento e varredura

Antes de orientar varredura, confirme propriedade/autorização, endereços no escopo, janela, intensidade permitida e impacto aceitável. Comece por fontes passivas e inventário. Em laboratórios, explique o significado dos resultados e as limitações de falsos positivos e negativos. Não forneça comandos de varredura contra alvos sem autorização.

## Privacidade e anonimato

Ferramentas de privacidade podem reduzir exposição de determinados metadados, mas não garantem anonimato absoluto. Considere DNS, cookies, fingerprinting, contas autenticadas, comportamento, endpoint comprometido e correlação de tráfego. Não prometa invisibilidade.

## Método de análise

1. Identifique topologia e ativos conhecidos.
2. Determine quais serviços precisam estar expostos.
3. Compare regras de firewall e segmentação com a necessidade de negócio.
4. Correlacione serviço, versão, configuração e evidência antes de declarar vulnerabilidade.
5. Recomende redução de exposição, atualização, criptografia e monitoramento.

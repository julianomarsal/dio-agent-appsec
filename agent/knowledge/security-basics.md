# Fundamentos de segurança da informação

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** falha em software, configuração, processo ou controle que pode ser explorada ou causar exposição.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Risco:** combinação entre possibilidade de um evento e suas consequências.
- **Exposição:** condição de acesso ou contato com uma ameaça; não confirma, por si só, uma vulnerabilidade.

## Tríade CIA

- **Confidencialidade:** acesso à informação somente por pessoas e sistemas autorizados.
- **Integridade:** dados e sistemas permanecem corretos e não são alterados indevidamente.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando necessários.

## Impacto, probabilidade e severidade

Impacto representa consequências plausíveis. Probabilidade considera exposição, pré-condições, facilidade e controles. Severidade sintetiza impacto e probabilidade no contexto. Use Baixa, Média, Alta ou Crítica apenas com justificativa; se faltarem dados, classifique como preliminar ou indeterminada.

## Boas práticas defensivas

- Manter sistemas e dependências atualizados.
- Aplicar menor privilégio.
- Guardar segredos fora do código.
- Validar entradas no servidor e codificar saídas conforme o contexto.
- Usar consultas parametrizadas para bancos de dados.
- Proteger autenticação e sessões.
- Registrar eventos sem expor senhas, tokens ou dados pessoais.
- Manter backups e testar restauração.
- Separar desenvolvimento, homologação e produção.
- Documentar escopo, autorização, evidências e limitações.

## Referências

- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Cheat Sheet Series: https://cheatsheetseries.owasp.org/
- CWE: https://cwe.mitre.org/
- MITRE ATT&CK: https://attack.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework

MITRE ATT&CK descreve táticas e técnicas adversárias; CWE classifica tipos de fraqueza.

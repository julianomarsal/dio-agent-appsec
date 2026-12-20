# Laboratório local: SQL Injection

Exemplo didático com Python e SQLite em memória. Não há conexão com a internet ou serviço externo.

## Executar

Requer Python 3.9+ e nenhuma dependência externa. Na raiz do projeto:

```bash
python examples/sql-injection/app_vulnerable.py
python examples/sql-injection/app_corrigido.py
```

A versão vulnerável concatena a entrada na consulta SQL. A corrigida usa parâmetros vinculados pelo driver SQLite. O banco é recriado em memória a cada execução.

Teste apenas neste laboratório descartável. Não reutilize técnicas em aplicações de terceiros.

## O que observar

- A concatenação mistura dados digitados com a estrutura SQL.
- A consulta parametrizada envia os valores separadamente.
- Valide login legítimo, senha incorreta e entradas com caracteres especiais.

## Referências

- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- MITRE ATT&CK T1190, quando aplicável a aplicações expostas: https://attack.mitre.org/techniques/T1190/

O conteúdo descreve o comportamento esperado; não representa evidência de execução.

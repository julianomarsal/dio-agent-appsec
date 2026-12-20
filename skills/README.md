# Skills do DIO Agent

Uma skill é um guia passo a passo que orienta o agente em uma tarefa. O harness lê o arquivo `AGENTS.md`, que registra quando cada skill deve ser usada.

## Criar uma skill

1. Crie uma pasta em `skills/` com nome curto em inglês.
2. Adicione `SKILL.md` com os campos `name` e `description` no cabeçalho YAML.
3. Descreva o processo em etapas claras.
4. Registre a skill na tabela de `AGENTS.md` e na tabela de `README.md`.

## Skill AppSec

A pasta `vulnerability-analysis/` contém uma skill para análise defensiva de código, aplicações e configurações próprias ou autorizadas. Ela exige contexto e escopo antes de propor testes e separa evidências, hipóteses e itens não verificados.

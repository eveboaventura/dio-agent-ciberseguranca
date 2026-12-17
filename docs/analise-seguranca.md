# 🛡️ Relatório de Análise de Vulnerabilidades

**Projeto:** DIO Agent — Mentor de Cibersegurança  
**Autora:** Eve Boaventura  
**Área:** Application Security (AppSec)  
**Tecnologias:** Python e SQLite

---

## 1. Objetivo

Demonstrar a importância da análise defensiva de
vulnerabilidades em aplicações e da utilização de
boas práticas de desenvolvimento seguro.

O estudo aborda a prevenção de SQL Injection,
a classificação de riscos e a validação de consultas
parametrizadas por meio de testes automatizados.

## 2. Contexto do laboratório

| Característica | Descrição |
|---|---|
| Ambiente | Laboratório local |
| Linguagem | Python |
| Banco de dados | SQLite em memória |
| Dados | Fictícios |
| Exposição à internet | Nenhuma |
| Framework de testes | Unittest |
| Finalidade | Educacional e defensiva |

## 3. Vulnerabilidade estudada

### SQL Injection

SQL Injection é uma vulnerabilidade que pode ocorrer
quando dados externos são incorporados à estrutura
de uma consulta SQL sem a separação adequada entre
instruções e valores.

Dependendo do contexto, essa vulnerabilidade pode
comprometer a segurança das informações armazenadas.

### Classificação técnica

| Referência | Identificação |
|---|---|
| Vulnerabilidade | SQL Injection |
| CWE | CWE-89 |
| OWASP Top 10 (2021) | A03 — Injection |
| Área de segurança | AppSec |

## 4. Causa do problema

A construção de consultas SQL por concatenação
de entradas externas pode permitir que valores
sejam interpretados como parte da instrução SQL.

Mesmo entradas legítimas contendo caracteres especiais,
como nomes com apóstrofos, podem provocar erros
em consultas construídas inadequadamente.

## 5. Impactos potenciais

Em uma aplicação vulnerável, os impactos podem incluir:

- Exposição de informações confidenciais.
- Alteração indevida de registros.
- Comprometimento de controles de acesso.
- Perda de integridade dos dados.
- Interrupção de serviços.

Esses impactos representam possibilidades teóricas
e não foram observados no laboratório.

## 6. Avaliação de riscos

Foi utilizada a matriz didática definida na skill
de análise de vulnerabilidades.

### Cenário hipotético

Aplicação pública com dados sensíveis, consultas
inseguras e controles preventivos insuficientes.

| Critério | Classificação | Justificativa |
|---|---|---|
| Impacto | 3 — Alto | Possível exposição de dados sensíveis |
| Probabilidade | 3 — Alta | Exposição pública e poucas barreiras |
| Pontuação | 9 | 3 × 3 |
| Severidade | 🔴 Alta | Classificação didática |

### Cenário do laboratório implementado

| Critério | Classificação | Justificativa |
|---|---|---|
| Impacto | 1 — Baixo | Dados fictícios e temporários |
| Probabilidade | 1 — Baixa | Ambiente local e consulta parametrizada |
| Pontuação | 1 | 1 × 1 |
| Risco residual estimado | 🟢 Baixo | Escopo limitado |

Os cenários possuem contextos diferentes.
As pontuações são ilustrativas e não representam
uma medição profissional baseada em CVSS.

## 7. Relação com MITRE ATT&CK

### T1190 — Exploit Public-Facing Application

A técnica T1190 descreve a exploração de aplicações
expostas publicamente como possível forma de
obtenção de acesso inicial.

Uma vulnerabilidade de SQL Injection pode estar
relacionada a essa técnica dependendo do contexto,
da exposição da aplicação e do comportamento observado.

O laboratório desenvolvido não possui exposição
pública e não foram executadas ações de exploração.

A referência ao MITRE ATT&CK possui finalidade
de contextualização teórica.

Referência oficial:

https://attack.mitre.org/techniques/T1190/

## 8. Implementação da medida preventiva

A aplicação utiliza consultas parametrizadas para
manter os valores separados da estrutura SQL.

Trecho implementado no app.py:

```python
def localizar(banco, nome):
    return banco.execute(
        "SELECT id FROM usuarios WHERE nome = ?",
        (nome,)
    ).fetchone()
```

### Benefícios

- Separação entre instruções SQL e dados.
- Tratamento adequado de caracteres especiais.
- Redução do risco de SQL Injection nessa consulta.
- Maior facilidade de manutenção.
- Aplicação de boas práticas de desenvolvimento seguro.

## 9. Validação com testes automatizados

Foram implementados quatro testes utilizando
a biblioteca unittest do Python.

| Teste | Objetivo | Resultado |
|---|---|---|
| test_apostrofo | Validar nome com apóstrofo | ✅ Aprovado |
| test_ausente | Consultar cadastro inexistente | ✅ Aprovado |
| test_vazio | Avaliar entrada vazia | ✅ Aprovado |
| test_parametro_separado | Verificar parametrização | ✅ Aprovado |

### Comandos de execução

```bash
python3 app.py
python3 -m unittest -v test_app
```

### Resultado observado

```text
Cadastro localizado: True

test_apostrofo ... ok
test_ausente ... ok
test_parametro_separado ... ok
test_vazio ... ok

Ran 4 tests in 0.001s

OK
```

### Resumo dos resultados

- Testes executados: 4
- Testes aprovados: 4
- Testes com falhas: 0
- Taxa de aprovação: 100%

## 10. Recomendações de segurança

- Utilizar consultas parametrizadas.
- Validar entradas conforme as regras da aplicação.
- Aplicar o princípio do menor privilégio.
- Proteger credenciais e informações sensíveis.
- Realizar revisões periódicas de código.
- Manter dependências atualizadas.
- Implementar testes de regressão.
- Monitorar eventos de segurança.

## 11. Limitações do estudo

O laboratório implementado realiza uma consulta
de cadastro em banco de dados temporário.

Não implementa um sistema completo de autenticação.

A vulnerabilidade foi estudada conceitualmente,
enquanto a implementação prática utilizou uma
consulta parametrizada.

Os testes confirmam os comportamentos avaliados
no código apresentado, sem garantir a ausência
de todas as possíveis vulnerabilidades.

A validação comportamental do DIO Agent no Hermes
constitui uma etapa separada da execução dos testes
automatizados em Python.

## 12. Conclusão

O estudo demonstra a importância de compreender
o contexto de uma vulnerabilidade antes de atribuir
uma classificação de risco.

A utilização de consultas parametrizadas e testes
automatizados contribui para o desenvolvimento
de aplicações mais seguras.

A especialização do DIO Agent busca incentivar
o pensamento crítico, a autonomia do estudante
e a adoção de práticas de segurança desde as
primeiras etapas do desenvolvimento.

## 13. Referências

- [CWE-89](https://cwe.mitre.org/data/definitions/89.html)
- [OWASP Top 10](https://owasp.org/Top10/)
- [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
- [Documentação SQLite Python](https://docs.python.org/3/library/sqlite3.html)
- [CVSS](https://www.first.org/cvss/)

## 14. Arquivos relacionados

- [Aplicação Python](../app.py)
- [Testes automatizados](../test_app.py)
- [Skill de segurança](../skills/vulnerability-analysis/SKILL.md)
- [Base de conhecimento](../agent/knowledge/security-basics.md)
- [Persona do agente](../agent/persona.md)

---

Desenvolvido por [Eve Boaventura](https://github.com/eveboaventura)

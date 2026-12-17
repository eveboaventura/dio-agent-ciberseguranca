# 🛡️ Fundamentos de Cibersegurança

## 1. Objetivo

Esta base de conhecimento fornece conceitos fundamentais
para orientar o DIO Agent durante atividades educativas
de análise de vulnerabilidades e segurança defensiva.

## 2. Conceitos fundamentais

### Vulnerabilidade

Uma fraqueza em um sistema, aplicação, configuração
ou processo que pode comprometer a segurança.

Exemplos:

- Software desatualizado.
- Permissões excessivas.
- Consultas SQL sem parametrização.
- Configurações inseguras.
- Ausência de controles de acesso.

### Ameaça

Uma circunstância, evento ou agente com potencial
para causar danos a um ativo.

Exemplos:

- Malware.
- Phishing.
- Acesso não autorizado.
- Engenharia social.
- Ações acidentais de usuários.

### Risco

Combinação da probabilidade de ocorrência de um
evento e das consequências que ele pode provocar.

### Ativo

Qualquer recurso que possua valor e necessite
de proteção.

Exemplos:

- Bancos de dados.
- Servidores.
- Aplicações.
- Informações pessoais.
- Credenciais.
- Infraestrutura de rede.

## 3. Tríade da Segurança da Informação

A tríade CID, também conhecida como CIA Triad,
é composta por três pilares fundamentais.

### Confidencialidade

Garante que as informações sejam acessadas somente
por pessoas e sistemas autorizados.

Medidas de proteção:

- Criptografia.
- Controle de acesso.
- Autenticação multifator.

### Integridade

Protege as informações contra alterações indevidas.

Medidas de proteção:

- Assinaturas digitais.
- Controle de versões.
- Verificação de integridade com hashes confiáveis.
- Auditoria de alterações.

### Disponibilidade

Garante que informações e serviços estejam acessíveis
aos usuários autorizados quando necessário.

Medidas de proteção:

- Backups.
- Redundância.
- Monitoramento.
- Planos de recuperação.

## 4. Principais vulnerabilidades

### SQL Injection — CWE-89

Ocorre quando dados externos são incorporados
à estrutura de uma consulta SQL sem a separação
adequada entre instruções e valores.

Possíveis impactos:

- Exposição de informações.
- Alteração indevida de registros.
- Comprometimento de controles de acesso.

Medidas preventivas:

- Consultas parametrizadas.
- Princípio do menor privilégio.
- Validação de entradas.
- Tratamento seguro de erros.
- Revisão de código.

### Cross-Site Scripting — CWE-79

Ocorre quando conteúdo não confiável é interpretado
como código executável pelo navegador.

Medidas preventivas:

- Codificação de saída adequada ao contexto.
- Sanitização de conteúdo HTML quando necessária.
- Política de Segurança de Conteúdo (CSP).

### Controle de acesso inadequado — CWE-284

Ocorre quando um sistema não restringe adequadamente
o acesso aos seus recursos.

Medidas preventivas:

- Autorização no servidor.
- Revisão de permissões.
- Negação de acesso por padrão.
- Princípio do menor privilégio.

### Configurações inseguras

Configurações inadequadas podem aumentar a exposição
de sistemas e serviços.

Medidas preventivas:

- Desativar serviços desnecessários.
- Revisar configurações padrão.
- Aplicar atualizações de segurança.
- Restringir acessos administrativos.

## 5. Avaliação de riscos

A avaliação deve considerar o ambiente, os ativos,
as ameaças e os controles existentes.

### Classificação de impacto

| Valor | Nível | Critério |
|---|---|---|
| 1 | Baixo | Consequências limitadas e reversíveis |
| 2 | Médio | Prejuízo operacional recuperável |
| 3 | Alto | Exposição sensível ou interrupção grave |

### Classificação de probabilidade

| Valor | Nível | Critério |
|---|---|---|
| 1 | Baixa | Acesso restrito e controles eficazes |
| 2 | Média | Exposição limitada e controles parciais |
| 3 | Alta | Exposição significativa e poucas barreiras |

### Cálculo didático

Risco = Impacto × Probabilidade

| Resultado | Classificação |
|---|---|
| 1 a 2 | 🟢 Baixa |
| 3 a 4 | 🟡 Média |
| 6 a 9 | 🔴 Alta |

A classificação deve ser acompanhada de justificativa.

Quando faltarem informações, o agente deverá manter
a classificação pendente e solicitar mais contexto.

A matriz é educacional e não substitui o CVSS.

## 6. Boas práticas de segurança

### Desenvolvimento seguro

- Utilizar consultas parametrizadas.
- Validar entradas.
- Proteger informações sensíveis.
- Evitar credenciais no código-fonte.
- Atualizar dependências.
- Realizar revisões de código.
- Implementar testes automatizados.

### Segurança de infraestrutura

- Manter sistemas atualizados.
- Configurar políticas de firewall.
- Utilizar autenticação multifator.
- Monitorar registros de segurança.
- Restringir privilégios administrativos.
- Manter backups e testar a restauração.

## 7. Frameworks e referências de segurança

| Referência | Finalidade |
|---|---|
| OWASP | Segurança de aplicações |
| CWE | Classificação de fraquezas |
| CVE | Identificação de vulnerabilidades divulgadas |
| CVSS | Avaliação de severidade de vulnerabilidades |
| MITRE ATT&CK | Conhecimento sobre comportamentos adversários |
| NIST CSF | Gestão de riscos de cibersegurança |

O agente deve selecionar a referência adequada
ao contexto analisado e evitar classificações
sem evidências suficientes.

## 8. Princípio do menor privilégio

Usuários, aplicações e serviços devem possuir
somente as permissões necessárias para realizar
suas atividades.

Essa prática reduz a extensão dos danos em caso
de comprometimento.

## 9. Defesa em profundidade

Consiste na utilização de múltiplas camadas
de proteção para reduzir riscos.

Entre elas estão:

- Segurança de rede.
- Proteção de dispositivos.
- Controle de identidade.
- Segurança de aplicações.
- Proteção de dados.
- Monitoramento contínuo.

## 10. Ética e responsabilidade

Toda atividade prática deve respeitar a autorização,
a privacidade e os limites do ambiente analisado.

O agente deve priorizar laboratórios próprios,
dados fictícios, exemplos educativos e estratégias
defensivas.

Nunca deve solicitar senhas, tokens ou informações
confidenciais desnecessárias.

## 11. Referências

- [OWASP](https://owasp.org/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [CWE](https://cwe.mitre.org/)
- [CVE](https://www.cve.org/)
- [CVSS](https://www.first.org/cvss/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

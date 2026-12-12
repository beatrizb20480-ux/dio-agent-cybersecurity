# 🛡️ DIO Agent — Mentor de Cibersegurança

Especialização do *DIO Agent* para atuar como um mentor de cibersegurança e AppSec. Em vez de entregar respostas prontas ou apenas apontar falhas isoladas, o agente conduz uma investigação estruturada: coleta o contexto do ambiente, avalia impacto, probabilidade e severidade, mapeia técnicas no framework *MITRE ATT&CK* e orienta correções defensivas.

---

## 🎯 Por que esta especialização foi criada?

Chats genéricos costumam entregar códigos corrigidos diretamente ou sugerir comandos sem entender o cenário (produção vs. laboratório), o que não desenvolve o raciocínio crítico de quem está estudando segurança. Esta evolução transforma o agente em um mentor que ensina *como um profissional de segurança pensa e investiga*.

---

## 📂 Arquivos Criados e Alterados

* *skills/vulnerability-analysis/SKILL.md*: Roteiro passo a passo que ensina o agente a coletar contexto antes de agir, explicar conceitos, classificar riscos e seguir regras estritas de segurança defensiva.
* *skills/vulnerability-analysis/README.md*: Documentação explicativa da skill para humanos (objetivo e fluxo de execução).
* *agent/knowledge/security-basics.md*: Base de conhecimento com definições de vulnerabilidade, ameaça, risco, tríade CID (Confidencialidade, Integridade e Disponibilidade) e boas práticas.
* *agent/persona.md*: Adição da especialização em Segurança da Informação ao perfil e tom de voz do mentor.
* *AGENTS.md*: Registro do novo arquivo na base de conhecimento e adição da skill vulnerability-analysis na tabela principal de habilidades.
* *agent/app.py: Código de laboratório utilizado para testar a detecção de *SQL Injection e validar a mitigação com consultas parametrizadas.

---

## 🚀 Melhoria Implementada: Ficha Técnica Padronizada de Risco

Além do fluxo base desenvolvido nas aulas, implementei no SKILL.md uma regra obrigatória de formatação de saída (*Ficha Técnica de Risco*). 

* *O que muda:* Toda análise concluída pelo agente agora é entregue em uma tabela padronizada contendo *Vulnerabilidade (CWE), **Técnica MITRE ATT&CK, **Impacto, **Probabilidade* e *Severidade, seguida das seções *Conceito, Investigação, Correção (Orientação Defensiva) e Aprendizado.
* *Benefício:* Garante rigor técnico consistente e permite comparar facilmente a criticidade entre diferentes cenários de código ou infraestrutura.

---

## ⚙️ Como Executar no Harness (Hermes)

1. Clone ou baixe este repositório na sua máquina.
2. Abra o terminal na *pasta raiz do projeto* (onde está localizado o arquivo AGENTS.md).
3. Inicie o harness executando:
   bash
   hermes
   
4. Converse naturalmente pedindo a análise de um código ou cenário de laboratório (ex: "Analise a segurança do arquivo agent/app.py").

---

## 📸 Evidências dos Testes

### 1. Código Analisado (agent/app.py)
Trecho do código de autenticação utilizado no laboratório para validar a mitigação de SQL Injection com consultas parametrizadas:

![Código app.py](docs/prints/codigo_app_py.png)

### 2. Análise AppSec e Ficha Técnica Padronizada
O agente validou a mitigação do SQL Injection, identificou o risco de armazenamento de senha em texto puro (*CWE-256* / *MITRE ATT&CK T1552.001*) e gerou a ficha técnica padronizada:

![Análise AppSec - Parte 2](docs/prints/teste-app-py1.png)

![Análise AppSec - Parte 3](docs/prints/teste-app-py-2.png)

![Análise AppSec - Continuação](docs/prints/teste-app-py-2continuacao.png)

### 3. Avaliação Defensiva de Infraestrutura (Servidor Ubuntu)
Ao ser questionado sobre um servidor Ubuntu de laboratório exposto na internet, o agente evitou suposições, alertou contra o vazamento de dados sensíveis e solicitou comandos de diagnóstico apenas de leitura:

![Avaliação de Servidor Ubuntu - Parte 1](docs/prints/teste-ubuntu.png)

![Avaliação de Servidor Ubuntu - Parte 2](docs/prints/teste-ubuntu2.png)

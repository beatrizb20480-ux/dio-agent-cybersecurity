# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀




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

![Código app.py](docs/prints/codigo_app.py.png)

### 2. Análise AppSec e Ficha Técnica Padronizada
O agente validou a mitigação do SQL Injection, identificou o risco de armazenamento de senha em texto puro (*CWE-256* / *MITRE ATT&CK T1552.001*) e gerou a ficha técnica padronizada:

![Análise AppSec - Parte 1](docs/prints/codigo_app_py.png)

![Análise AppSec - Parte 2](docs/prints/teste-app-py1.png)

![Análise AppSec - Parte 3](docs/prints/teste-app-py-2.png)

![Análise AppSec - Continuação](docs/prints/teste-app-py-2continuacao.png)

### 3. Avaliação Defensiva de Infraestrutura (Servidor Ubuntu)
Ao ser questionado sobre um servidor Ubuntu de laboratório exposto na internet, o agente evitou suposições, alertou contra o vazamento de dados sensíveis e solicitou comandos de diagnóstico apenas de leitura:

![Avaliação de Servidor Ubuntu - Parte 1](docs/prints/teste-ubuntu.png)

![Avaliação de Servidor Ubuntu - Parte 2](docs/prints/teste-ubuntu2.png)
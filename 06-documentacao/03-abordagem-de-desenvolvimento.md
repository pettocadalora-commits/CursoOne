# Abordagem de desenvolvimento

O curso é tratado como um projeto de software: o conteúdo fica em Markdown num repositório Git, o site é gerado a partir dele e o Claude Code produz tudo dentro do repositório, com revisão em etapas.

## 1. Base: GitHub + Astro Starlight
- O Starlight é um tema de documentação sobre o Astro. Já vem com navegação, busca, SEO, tipografia e destaque de código, e é open source (MIT).
- Deploy na Vercel, com uma prévia a cada mudança.

## 2. Fonte única do currículo
Um arquivo `curriculo.yaml` guarda níveis, módulos, lições e entregas. Dele saem o menu do site, os esqueletos das lições e os infográficos, que viram componentes do site.

## 3. Design antes do conteúdo
- Design system: cores por nível, tipografia e componentes (Lição, Exercício, Checklist, Entrega e o selo "verificado em").
- A exploração visual acontece no canvas de design do Claude. A implementação, no Claude Code com a skill oficial `frontend-design`.

## 4. Produção no Claude Code
- Um `CLAUDE.md` "constitucional": público, tom, vocabulário, modelo de lição e o que o curso não cobre.
- Skills próprias: `escrever-licao`, `revisar-licao` (confere fatos contra a documentação oficial) e `gerar-exercicio`.
- Subagentes separados para escrita, revisão técnica e revisão pedagógica, com aprovação humana entre as fases.

## 5. Fatia vertical antes de escalar
Um módulo completo de ponta a ponta antes dos outros. Sugestão: o módulo 2 do Nível 1, Prompting.

## 6. Manutenção
Cada lição guarda a data de verificação e as fontes. Uma tarefa mensal procura mudanças na documentação do Claude e abre issues.

## Ordem das fases
1. Fundação: repositório, Starlight, CLAUDE.md e currículo
2. Design system
3. Fatia vertical + piloto com 2 ou 3 pessoas
4. Restante do Nível 1
5. Níveis 2 e 3

## Divisão de papéis
| Onde | Papel |
|---|---|
| **Claude Code** (local, no repositório) | Implementação: site, componentes, lições, commits e PRs. Roda `npm run dev` para ver o design ao vivo |
| **Chat no Project "Curso #1"** | Orquestração: currículo, decisões, plano de fases, revisão de PRs, issues e tarefas recorrentes |
| **Canvas de design** | Exploração visual antes de virar código |

Regra: só um lado edita cada branch por vez.

## Próximos passos
1. Conectar o GitHub ao Claude (Configurações → Conectores) e liberar o repositório CursoOne.
2. Primeiro PR com os arquivos de fundação: CLAUDE.md, `curriculo.yaml`, plano de fases e estrutura de pastas.
3. Abrir o repositório no Claude Code e começar pelo design system.

# Coleção de Cursos Claude · pacote de trabalho

Tudo o que foi produzido na conversa de 26/11/2026: os infográficos dos 3 níveis, o mapa da coleção e as decisões de abordagem.

## Conteúdo da pasta

| Pasta | O que tem |
|---|---|
| `01-infograficos/png/` | Os 3 pôsteres como imagem (1440 × 2520 px) |
| `01-infograficos/html/` | Os mesmos pôsteres como páginas HTML autônomas: abra no navegador ou imprima em PDF |
| `02-canvas-fonte/` | Os arquivos-fonte do canvas de design (`.dc.html` + `canvas.json`). Só funcionam dentro do canvas do Claude |
| `03-whiteboard/` | O mapa da coleção em Markdown |
| `04-referencia/` | O infográfico original que serviu de ponto de partida |
| `05-scripts/` | `gen.py` (gera os níveis 2 e 3 a partir do nível 1) e `render.js` (converte `.dc.html` em HTML autônomo) |
| `06-documentacao/` | Análise do infográfico original, abordagem de desenvolvimento e divisão de papéis |

## Links originais no Claude

- Canvas com os 3 infográficos: https://claude.ai/artifact/Wbp3kiJ6njHBGQsSGSUGFc
- Whiteboard do mapa da coleção: https://claude.ai/artifact/7XymrwW1FbRZQ5axPx6aUr
- Repositório: https://github.com/pettocadalora-commits/CursoOne (mantido localmente pelo Claude Code; novidades das conversas no Claude entram em `06-documentacao/`)

## Como usar o script `render.js`

```bash
node 05-scripts/render.js 02-canvas-fonte/Main.dc.html saida.html
```

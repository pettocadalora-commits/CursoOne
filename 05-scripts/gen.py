import json, re, sys
src = open('/home/claude/canvas/project/Main.dc.html').read()

def block(start, end, s):
    i = s.index(start); j = s.index(end, i) + len(end)
    return i, j

def make(cfg):
    s = src
    s = s.replace('<title>Curso Claude na Prática</title>', f"<title>{cfg['title']}</title>")
    s = s.replace('>Do primeiro prompt ao processo automatizado<', f">{cfg['eyebrow']}<")
    s = s.replace('font-weight: 700; letter-spacing: -0.02em">Claude na Prática<', f"font-weight: 700; letter-spacing: -0.02em\">{cfg['title']}<")
    s = s.replace('8 módulos · 40 lições · cada módulo termina com uma entrega real', cfg['subtitle'])
    # trilhas box
    i, j = block('<div style="display: flex; flex-direction: column; gap: 8px; font-size: 14px; color: #4A4E57; min-width: 300px">', '</header>', s)
    s = s[:i] + cfg['trilhas'] + '\n</header>' + s[j:]
    # accent colors
    for a, b in cfg['colors'].items():
        s = s.replace(a, b)
    s = s.replace('Como trabalhar com o Claude em qualquer tarefa', cfg['flowTitle'])
    # formula panel
    i, j = block('Fórmula do prompt</h3>', '</p>\n</div>', s)
    s = s[:i] + cfg['formula'] + '\n</div>' + s[j:]
    s = s.replace('>Confira antes de usar<', f">{cfg['checksTitle']}<")
    s = s.replace('>Fluxo de automação<', f">{cfg['autoTitle']}<")
    s = s.replace('>Projeto final</h3>', f">{cfg['finalTitle']}</h3>")
    s = s.replace('Escolha um processo que você faz todo mês, como um fechamento, um relatório ou um cadastro, e entregue-o automatizado, documentado e conferido.', cfg['finalText'])
    s = s.replace('Critério de sucesso: alguém da equipe consegue rodar sem você.', cfg['finalCrit'])
    s = s.replace('Ritmo sugerido: 1 módulo por semana · 8 semanas', cfg['foot1'])
    s = s.replace('Pratique com tarefas reais do seu trabalho, não com exemplos inventados', cfg['foot2'])
    # data
    i = s.index('    const L = ('); j = s.index('    return { modules')
    s = s[:i] + cfg['data'] + s[j:]
    return s

def js(modules, flow, features, checks, mistakes, auto):
    out = "    const L = (num, arr) => arr.map((t, i) => ({ n: num + '.' + (i + 1), t }));\n"
    ms = []
    for k, m in enumerate(modules, 1):
        ms.append({'num': f'{k:02d}', 'title': m[0], 'biz': m[1], 'tech': m[2], 'goal': m[3], 'lessons': [{'n': f'{k}.{i+1}', 't': t} for i, t in enumerate(m[4])], 'deliver': m[5]})
    d = lambda x: json.dumps(x, ensure_ascii=False)
    out += f"    const modules = {d(ms)};\n"
    out += f"    const flow = {d([{'n': f'{i+1:02d}', 't': a, 'd': b} for i,(a,b) in enumerate(flow)])};\n"
    out += f"    const features = {d([{'t': a, 'd': b} for a,b in features])};\n"
    out += f"    const checks = {d(checks)};\n"
    out += f"    const mistakes = {d(mistakes)};\n"
    out += f"    const auto = {d([{'n': str(i+1), 't': t} for i,t in enumerate(auto)])};\n"
    return out

def formula(title, items, quote):
    li = '\n'.join(f'<li><b>{a}</b> · {b}</li>' for a, b in items)
    return (f"{title}</h3>\n<ul style=\"display: flex; flex-direction: column; gap: 8px; font-size: 14px; line-height: 1.4\">\n{li}\n</ul>\n"
            f"<p style=\"margin: 0; font-size: 13px; line-height: 1.45; color: #4A4E57; background: #F6F4EF; border-radius: 8px; padding: 10px 12px\">“{quote}”</p>")

SW = '<div style="display: flex; align-items: center; gap: 10px"><span style="width: 14px; height: 14px; border-radius: 4px; background: {c}"></span><span><b style="color: #17191E">{a}</b> · {b}</span></div>'
def trilhas(head, rows):
    r = '\n'.join(SW.format(c=c, a=a, b=b) for c, a, b in rows)
    return f'<div style="display: flex; flex-direction: column; gap: 8px; font-size: 14px; color: #4A4E57; min-width: 300px">\n<p style="margin: 0; font-weight: 600; color: #17191E">{head}</p>\n{r}\n</div>'

n2 = dict(
  title='Claude no Trabalho', eyebrow='Nível 2 · Intermediário · De usuário a construtor',
  subtitle='8 módulos · 40 lições · ferramentas reutilizáveis para você e a equipe',
  trilhas=trilhas('Duas trilhas', [('#D4572A','Negócio','1 → 2 → 3 → 4 → 5 → 7 → 8'),('#2E5AAC','Técnica','todos os módulos, 1 a 8')]),
  colors={'#B8461C':'#17665A','#F0A07E':'#7FD3C3','background: #D4572A; color: #FFFFFF':'background: #1F7A6B; color: #FFFFFF','border-top: 3px solid #D4572A':'border-top: 3px solid #2FA08C'},
  flowTitle='Ciclo de vida de uma ferramenta da equipe',
  formula=formula('Anatomia de uma skill', [('Nome e descrição','quando usar'),('Passo a passo','o processo em ordem'),('Regras','o que sempre e o que nunca'),('Exemplos','entrada e saída esperadas'),('Arquivos de apoio','modelos, scripts, glossário')],
     'Skill fechamento-carteira: use no 1º dia útil. Baixe o relatório, confira os totais contra o mês anterior e sinalize variações acima de 5%.'),
  checksTitle='Antes de entregar à equipe', autoTitle='Da tarefa à ferramenta', finalTitle='Projeto do nível',
  finalText='Pegue o processo que você automatizou no Nível 1 e transforme-o numa ferramenta da equipe: skill, dados conectados, rotina agendada e documentação.',
  finalCrit='Critério de sucesso: a equipe usa toda semana e sabe a quem recorrer.',
  foot1='Ritmo sugerido: 1 módulo por semana · 8 semanas', foot2='Pré-requisito: Nível 1 ou teste de entrada',
  data=js([
    ('Projects e bases de conhecimento',True,True,'Montar contextos fixos que a equipe inteira reaproveita.',['Instruções de Project que funcionam','Organizar arquivos de referência','Glossário e regras do negócio','Projects compartilhados','Manter o contexto atualizado'],'Um Project da equipe com regras e glossário'),
    ('Skills sob medida',True,True,'Ensinar ao Claude os processos da empresa, passo a passo.',['Anatomia de uma skill','Instruções e exemplos','Scripts e arquivos de apoio','Testar com casos reais','Versionar e compartilhar'],'Uma skill para um processo da sua área'),
    ('Conectores e MCP',True,True,'Ligar o Claude às fontes de dados da empresa com segurança.',['Como o MCP funciona','Escolher e configurar conectores','Cruzar várias fontes numa tarefa','Acessos e permissões','Quando um conector não basta'],'Uma tarefa que cruza dois sistemas'),
    ('Análise avançada',True,True,'Trabalhar com bases grandes e análises que se repetem.',['Python para análise, sem ser dev','Limpar e consolidar bases','Dashboards que se atualizam','Estatística básica com o Claude','Documentar a análise'],'Um dashboard recorrente da sua área'),
    ('Automações agendadas',True,True,'Rotinas que rodam no horário certo e avisam quando falham.',['Tarefas agendadas na prática','Claude + Power Automate','Entradas, saídas e arquivos','Erros e alertas','Registro do que foi feito'],'Uma rotina diária com alerta de falha'),
    ('Claude Code para dados',False,True,'Scripts confiáveis para extrair, tratar e carregar dados.',['Projeto, pastas e CLAUDE.md','Extrair de SAP, APIs e planilhas','SQL e DAX com revisão','Testes simples para scripts','Git básico'],'Um pipeline de dados versionado'),
    ('Qualidade das respostas',True,True,'Medir se o resultado está bom antes de confiar nele.',['O que é uma boa resposta','Checklists e gabaritos','Comparar versões de prompt','Revisão por um segundo agente','Corrigir a causa dos erros'],'Um checklist de qualidade para sua skill'),
    ('Projeto: kit da equipe',True,True,'Empacotar o que você construiu para outros usarem.',['O que vale empacotar','Documentação curta e clara','Treinar a equipe','Coletar feedback','Plano de manutenção'],'Um kit que a equipe usa sem você'),
  ],[('Mapear o processo','Quem faz, quando e com que dados.'),('Escrever a skill','Passos, regras e exemplos.'),('Conectar os dados','Conectores ou scripts.'),('Testar com casos reais','Inclua os casos difíceis.'),('Automatizar','Agende e configure alertas.'),('Documentar e treinar','Para rodar sem você.')],
  [('Projects','Contexto da equipe'),('Skills','Processos da empresa'),('MCP','Fontes de dados'),('Tarefas agendadas','Rotinas no horário'),('Claude Code','Scripts e pipelines'),('Python','Análise sob demanda'),('Subagentes','Revisão independente'),('Artefatos','Painéis e relatórios vivos')],
  ['A skill funciona com os casos difíceis?','Uma falha gera aviso para alguém?','Cada acesso é o mínimo necessário?','Outra pessoa entende a documentação?','Existe um responsável pela manutenção?'],
  ['Skill genérica demais','Automatizar sem tratar falhas','Dar acesso amplo a todos os sistemas','Não testar com dados reais','Ferramenta que só o autor entende','Esquecer de atualizar o contexto'],
  ['Fez à mão três vezes? Documente','O passo a passo vira um prompt fixo','Prompt estável vira skill','Skill + dados conectados vira automação','Automação ganha alertas e registro','A equipe adota e dá feedback']))

n3 = dict(
  title='Construindo com Claude', eyebrow='Nível 3 · Avançado · Da API ao agente em produção',
  subtitle='8 módulos · 40 lições · sistemas e agentes sobre a API',
  trilhas=trilhas('Trilha técnica', [('#5B4FC4','Pré-requisitos','Nível 2 + Python ou JavaScript'),('#5B4FC4','Recomendado','noções de API e Git')]),
  colors={'#B8461C':'#4A3FA8','#F0A07E':'#B9B0F5','background: #D4572A; color: #FFFFFF':'background: #4A3FA8; color: #FFFFFF','border-top: 3px solid #D4572A':'border-top: 3px solid #7B6FE0'},
  flowTitle='Do protótipo à produção',
  formula=formula('Anatomia de um prompt de sistema', [('Identidade','papel e público'),('Objetivo','o que é sucesso'),('Regras','limites e prioridades'),('Ferramentas','quando usar cada uma'),('Formato','estrutura da saída')],
     'Você é o agente de conciliação. Consulte o SAP antes de concluir. Nunca altere lançamentos: proponha e peça aprovação.'),
  checksTitle='Antes de ir para produção', autoTitle='Arquitetura de um agente', finalTitle='Projeto do nível',
  finalText='Transforme a ferramenta do Nível 2 num agente: ele recebe o pedido, consulta os sistemas, executa e reporta, com evals, logs e aprovação humana nas etapas críticas.',
  finalCrit='Critério de sucesso: as métricas mostram ganho real e toda ação fica registrada.',
  foot1='Ritmo sugerido: 1 módulo a cada 1 ou 2 semanas', foot2='Pré-requisito: Nível 2 + Python ou JavaScript básico',
  data=js([
    ('API e SDKs',False,True,'Chamar o Claude pelo código, com controle total.',['Chaves, modelos e primeiros pedidos','SDK em Python e TypeScript','Mensagens, papéis e streaming','Imagens, PDFs e arquivos','Erros, limites e novas tentativas'],'Um serviço que resume documentos via API'),
    ('Engenharia de contexto',False,True,'Decidir o que entra no contexto, em que ordem e por quê.',['Prompts de sistema eficazes','Saídas estruturadas (JSON)','Contexto longo e recuperação (RAG)','Memória entre sessões','Compactar conversas longas'],'Um prompt de sistema versionado e testado'),
    ('Ferramentas e MCP',False,True,'Dar ao Claude ações reais sobre seus sistemas.',['Uso de ferramentas (tool use)','Desenhar boas ferramentas','Criar um servidor MCP','Autenticação e escopo','Publicar para a equipe'],'Um servidor MCP para um sistema interno'),
    ('Agentes',False,True,'Construir agentes que planejam, agem e se corrigem.',['O laço: pensar, agir, observar','Agent SDK na prática','Subagentes e divisão de trabalho','Pontos de aprovação humana','Quando não usar um agente'],'Um agente que executa um processo inteiro'),
    ('Avaliações e testes',False,True,'Saber, com números, se uma mudança melhorou ou piorou.',['Montar casos de teste','Notas automáticas e por modelo','Testes de regressão','Comparar modelos e prompts','Monitorar em produção'],'Evals rodando a cada mudança'),
    ('Custo e desempenho',False,True,'Entregar rápido e barato sem perder qualidade.',['O modelo certo para cada tarefa','Cache de prompt','Processamento em lote','Latência e streaming','Orçamento e alertas de gasto'],'Um relatório de custo por tarefa'),
    ('Segurança e governança',False,True,'Proteger dados, sistemas e pessoas.',['Injeção de prompt e defesas','LGPD e dados pessoais','Menor privilégio para agentes','Registros de auditoria','Políticas de uso na empresa'],'Uma revisão de segurança do seu agente'),
    ('Projeto: agente em produção',False,True,'Levar um agente do protótipo ao uso diário.',['Arquitetura e implantação','Observabilidade e logs','Plano de incidentes','Melhoria contínua com evals','Apresentar resultados ao negócio'],'Um agente em produção, medido e seguro'),
  ],[('Prototipar','Prompt e ferramentas mínimos.'),('Medir','Evals antes de otimizar.'),('Proteger','Segurança e limites.'),('Otimizar','Modelo, cache e lote.'),('Implantar','Logs, alertas e aprovações.'),('Evoluir','Cada falha vira um teste.')],
  [('Messages API','A base de tudo'),('Tool use','Ações em sistemas'),('MCP','Integrações padronizadas'),('Agent SDK','Agentes completos'),('Saídas estruturadas','JSON confiável'),('Cache de prompt','Menos custo e latência'),('Batch','Grande volume, menor custo'),('Evals','Qualidade medida')],
  ['As evals passam acima da meta?','Ações irreversíveis pedem aprovação?','Conteúdo externo é tratado como dado, não como ordem?','O custo por tarefa cabe no orçamento?','Os logs permitem refazer cada decisão?'],
  ['Agente onde um script resolve','Otimizar sem medir antes','Ferramentas vagas ou sobrepostas','Confiar em texto vindo de fora','Permissões amplas demais','Ir para produção sem logs'],
  ['Entrada: pedido, evento ou agenda','Contexto: prompt de sistema e memória','Planejamento pelo modelo','Ações via ferramentas e MCP','Verificação e aprovação humana','Saída, logs e métricas']))

open('/home/claude/canvas/project/Nivel2.dc.html','w').write(make(n2))
open('/home/claude/canvas/project/Nivel3.dc.html','w').write(make(n3))
m = src.replace('>Do primeiro prompt ao processo automatizado<','>Nível 1 · Iniciante · Do primeiro prompt ao processo automatizado<')
open('/home/claude/canvas/project/Main.dc.html','w').write(m)
for f in ['Nivel2','Nivel3']:
    t = open(f'/home/claude/canvas/project/{f}.dc.html').read()
    print(f, len(t), 'Fórmula do prompt' in t, 'Claude na Prática' in t, '#B8461C' in t)

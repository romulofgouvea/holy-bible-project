#!/usr/bin/env python3
"""Gera docs/telas-e2e.md e _reversa_docs/index.html. Uso: python3 scripts/docs-telas.py [pasta-das-capturas]
Com a pasta, recria docs/img a partir de <pasta>/<id>.png (precisa de Pillow)."""
import base64, html, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "docs" / "img"

# id, título, como chegar, o que conferir
SCREENS = [
    ("biblia", "Bíblia (leitura)", "Menu lateral > Bíblia", ["Título Bíblia Online", "Chips de versão, livro e capítulo", "Barra de progresso no topo ao rolar"]),
    ("menu-lateral", "Menu lateral", "Ícone ☰", ["Bíblia, Estudos, Pesquisar, Anotações, Coleções, Plano de Leitura, Estatísticas, Configurações", "5 toques na versão abrem as novidades"]),
    ("menu-leitura", "Ações da leitura", "Ícone ⋮ na leitura", ["Pesquisar, Histórico, Comparar Versão", "Com comparação ativa: Fechar Comparação"]),
    ("aparencia", "Aparência (Aa)", "Ícone T na leitura", ["Seções Texto, Cores, Exibição e Tela", "Switches Títulos, Números, Desenhos, Modo sem distração", "Restaurar tudo no fim"]),
    ("seletor-versao", "Seletor de versão", "Chip da versão", ["ACF, ARA, NAA, NVI, NVT"]),
    ("seletor-livro", "Seletor de livro", "Chip do livro", ["Grupos por testamento", "66 livros"]),
    ("seletor-capitulo", "Seletor de capítulo", "Chip do capítulo", ["Grade de capítulos", "Depois vem o passo de versículo"]),
    ("acoes-versiculo", "Ações do versículo", "Tocar em um versículo", ["Compartilhar, copiar, estudo, Adicionar à coleção, Comentar, Desenhar, Fechar", "Linha de 7 cores"]),
    ("nota", "Comentário", "Ações do versículo > Comentar", ["Referência no topo", "Salvar Comentário"]),
    ("adicionar-colecao", "Adicionar à coleção", "Ações do versículo > marcador", ["Criar Nova Coleção"]),
    ("desenho", "Modo desenho", "Ações do versículo > Desenhar", ["Barra com cores, espessura, caneta, marcador, borracha", "Concluir"]),
    ("historico-com-itens", "Histórico", "⋮ > Histórico, após trocar de capítulo", ["Entradas mais novas primeiro", "Vazio: Nenhum histórico encontrado"]),
    ("comparar-split", "Comparação de versões", "⋮ > Comparar Versão > escolher versão", ["Dois painéis com rótulo da versão", "Botão ⋯ na divisória"]),
    ("audio", "Player de áudio", "Ícone de fone (somente ARA)", ["Play, velocidade, ajustes, barra de progresso, fechar", "Versículo em reprodução destacado"]),
    ("pesquisar", "Pesquisar", "Menu lateral > Pesquisar", ["Campo Pesquisar na Bíblia...", "Filtro Bíblia toda, livro ou capítulo"]),
    ("pesquisa-referencia", "Atalho de referência", "Digitar Jo 3:16", ["Card João 3:16 acima dos resultados"]),
    ("estudos", "Estudos", "Menu lateral > Estudos", ["Lista com título e data", "⋮: Novo Estudo, Excluir Estudos, Compartilhar"]),
    ("editor-estudo", "Editor de estudo", "Tocar em um estudo", ["Barra com versículo, desenho, tamanho e formatação"]),
    ("anotacoes", "Anotações", "Menu lateral > Anotações", ["Abas Comentários, Cores, Desenhos", "Buscar nas anotações", "Segurar um card seleciona"]),
    ("colecoes", "Coleções", "Menu lateral > Coleções", ["Lista ou Nenhuma coleção"]),
    ("plano-lista", "Plano de leitura", "Menu lateral > Plano de Leitura", ["Meus planos com progresso", "Vazio: Criar plano"]),
    ("plano-detalhe", "Detalhe do plano", "Tocar em um plano", ["Início, fim previsto, PROGRESSO DE LEITURA", "Chips do dia"]),
    ("estatisticas", "Estatísticas", "Menu lateral > Estatísticas", ["% da Bíblia lida", "Sequência atual, melhor sequência, dias, planos ativos"]),
    ("configuracoes", "Configurações", "Menu lateral > Configurações", ["Modo Escuro, Cor do Aplicativo, Vibração, Lembrete de leitura"]),
    ("zona-perigo", "Backup e zona de perigo", "Configurações, fim da lista", ["Backup Automático, Exportar, Restaurar", "Limpar Histórico, Limpar Plano de Leitura, Limpar Tudo"]),
    ("dados-apagados", "Depois de Limpar Tudo", "Limpar Tudo > confirmar", ["Aviso Dados apagados", "Tema, plano, estudos, anotações, destaques e histórico zerados sem reiniciar"]),
    ("downloads", "Downloads de áudio", "Configurações > Downloads de Áudio", ["Lista de versões"]),
    ("downloads-livros", "Downloads por versão", "Tocar em uma versão", ["Armazenamento, Baixar todos os livros, capítulos por livro"]),
    ("lixeira", "Lixeira de estudos", "Configurações > Gerenciar estudos excluídos", ["Lixeira vazia ou lista"]),
    ("novidades", "Novidades", "Menu lateral > tocar 5 vezes na versão", ["Lista de mudanças da versão"]),
]


def main():
    if len(sys.argv) > 1:
        from PIL import Image
        IMG.mkdir(parents=True, exist_ok=True)
        for sid, *_ in SCREENS:
            shot = Image.open(pathlib.Path(sys.argv[1]) / f"{sid}.png").convert("RGB")
            shot.resize((360, 780)).save(IMG / f"{sid}.jpg", quality=75)

    md = ["# Telas para o teste e2e", "", "Gerado por `scripts/docs-telas.py`; edite a lista no script. Capturas do emulador 1080x2340.", ""]
    page = ["<!doctype html><meta charset=utf-8><title>Telas para o teste e2e</title>",
            "<style>body{font:16px system-ui;max-width:900px;margin:auto;padding:16px}section{display:flex;gap:24px;flex-wrap:wrap;border-top:1px solid #ccc;padding:16px 0}img{width:270px;height:585px}</style>",
            "<h1>Telas para o teste e2e</h1>"]
    for sid, title, path, checks in SCREENS:
        data = base64.b64encode((IMG / f"{sid}.jpg").read_bytes()).decode()
        md += [f"## {title}", "", f"**Como chegar:** {path}", "", *[f"- [ ] {c}" for c in checks], "", f'<img src="img/{sid}.jpg" width="270" alt="{title}">', ""]
        items = "".join(f"<li>{html.escape(c)}</li>" for c in checks)
        page.append(f'<section id="{sid}"><img src="data:image/jpeg;base64,{data}" alt="{html.escape(title)}"><div><h2>{html.escape(title)}</h2><p><b>Como chegar:</b> {html.escape(path)}</p><ul>{items}</ul></div></section>')

    (ROOT / "docs" / "telas-e2e.md").write_text("\n".join(md), encoding="utf-8")
    site = ROOT / "_reversa_docs"
    site.mkdir(exist_ok=True)
    (site / "index.html").write_text("\n".join(page), encoding="utf-8")
    print(len(SCREENS), "telas")


main()

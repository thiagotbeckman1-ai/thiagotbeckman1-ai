"""Gera os cartões SVG animados do perfil (versão desktop e -celular).
Uso: python3 assets/gerar.py
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
NAVY, NAVY2, GOLD, GOLD2, TXT, MUTED = "#101D32", "#17284A", "#D8B779", "#B8995F", "#F4F6F8", "#9FB0C8"
FONT = "'Segoe UI', Helvetica, Arial, sans-serif"


def svg(w, h, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>
.c{{opacity:0;animation:in .7s ease forwards}}
@keyframes in{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:translateY(0)}}}}
.t{{font:700 13px {FONT};letter-spacing:3px;fill:{GOLD}}}
.b{{font:700 26px {FONT};fill:{TXT}}}
.bs{{font:700 20px {FONT};fill:{TXT}}}
.s{{font:400 13px {FONT};fill:{MUTED}}}
.tag{{font:600 11px {FONT};fill:{GOLD};letter-spacing:1px}}
</style>
<rect width="{w}" height="{h}" rx="16" fill="{NAVY}"/>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{GOLD2}" stroke-opacity=".35"/>
{body}
</svg>'''


def grid(name, title, items, cols, w, card_h=110, big="b", tag=False):
    pad, gap, top = 24, 14, 56
    rows = -(-len(items) // cols)
    cw = (w - 2 * pad - gap * (cols - 1)) / cols
    h = top + rows * card_h + (rows - 1) * gap + pad
    parts = [f'<text x="{pad}" y="36" class="t">{escape(title)}</text>']
    for i, it in enumerate(items):
        r, c = divmod(i, cols)
        x, y = pad + c * (cw + gap), top + r * (card_h + gap)
        head, lines = it[0], it[1:]
        g = [f'<g class="c" style="animation-delay:{0.12 * i:.2f}s">',
             f'<rect x="{x:.1f}" y="{y}" width="{cw:.1f}" height="{card_h}" rx="12" fill="{NAVY2}"/>',
             f'<rect x="{x:.1f}" y="{y}" width="4" height="{card_h}" rx="2" fill="{GOLD}"/>']
        ty = y + 40
        g.append(f'<text x="{x + 18:.1f}" y="{ty}" class="{big}">{escape(head)}</text>')
        for j, ln in enumerate(lines):
            cls = "tag" if (tag and j == 0) else "s"
            g.append(f'<text x="{x + 18:.1f}" y="{ty + 24 + 19 * j}" class="{cls}">{escape(ln)}</text>')
        g.append("</g>")
        parts.append("".join(g))
    (OUT / f"{name}.svg").write_text(svg(w, int(h), "\n".join(parts)), encoding="utf-8")


def both(name, title, items, cols_d, cols_m, **kw):
    grid(name, title, items, cols_d, 860, **kw)
    grid(f"{name}-celular", title, items, cols_m, 420, **kw)


both("papeis", "O QUE FAÇO HOJE", [
    ("CEO", "GTS · Global Tech Solutions"),
    ("Consultor", "Vendas, IA e Dados"),
    ("Builder", "Agentes de IA e SaaS"),
    ("Executivo", "Vendas enterprise e C-level"),
], 4, 1, card_h=96)

both("numeros", "EM NÚMEROS", [
    ("15+", "anos em vendas", "e negócios"),
    ("8", "empresas de dados,", "crédito e tecnologia"),
    ("4", "apps no portfólio", "da GTS"),
    ("6", "agentes de IA", "de nível C"),
], 4, 2, card_h=120)

both("cases", "PORTFÓLIO GTS", [
    ("SearchIN", "B2C", "searchin.com.br"),
    ("DataPlay", "B2C · BEACH TENNIS", "análise de desempenho com IA"),
    ("SpeakIN", "B2C · IDIOMAS", "aprendizado de idiomas com IA"),
    ("Radar 360", "B2B · PROSPECÇÃO", "inteligência para achar clientes"),
    ("Agente de Cobrança", "B2B · CRÉDITO", "prioriza quem cobrar primeiro"),
    ("Agentes C-level", "B2B · GESTÃO", "CMO · CINO · DPO · COO · CCO · CLO"),
], 3, 1, card_h=118, big="bs", tag=True)

both("trajetoria", "TRAJETÓRIA", [
    ("Serasa Experian", "dados e crédito"),
    ("BoaVista", "Equifax · dados e crédito"),
    ("DocuSign", "assinatura digital"),
    ("SPC Brasil", "dados e crédito"),
    ("PagBank", "meios de pagamento"),
    ("Sankhya", "ERP"),
    ("Auto Avaliar", "setor automotivo"),
    ("Dealerspace", "setor automotivo"),
], 4, 2, card_h=92, big="bs")

both("metodo", "COMO EU TRABALHO", [
    ("1 · Diagnosticar", "entender a venda e a dor real"),
    ("2 · Desenhar", "processo, dados e agente certo"),
    ("3 · Construir", "MVP enxuto, custo perto de zero"),
    ("4 · Medir", "indicador real, sem número inventado"),
], 2, 1, card_h=100, big="bs")

both("principios", "PRINCÍPIOS DOS AGENTES", [
    ("Dado no cliente", "o agente roda na infraestrutura", "de quem contrata"),
    ("LGPD desde o início", "privacidade no desenho,", "não no fim"),
    ("Pessoa no comando", "o time decide, o agente", "prioriza e sugere"),
    ("Sem métrica inventada", "só número que dá", "para conferir"),
], 2, 1, card_h=120, big="bs")

print("SVGs gerados em", OUT)

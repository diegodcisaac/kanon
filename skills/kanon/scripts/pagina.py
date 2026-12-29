#!/usr/bin/env python3
"""Desenha um MARCA.md em uma página (formato marca-md 0.2).

Uso: python3 pagina.py MARCA.md [saida.html]

Gera um arquivo HTML único, sem nada de fora: abre sem internet, no
computador ou no celular. Tudo o que aparece vem do MARCA.md. A página só
calcula duas coisas: o contraste de cada cor com preto e com branco
(fórmula da WCAG 2) e quantos dias faltam para cada prova vencer.
Se uma regra tiver "Arquivo:" com uma imagem ao lado do MARCA.md, o arquivo
entra na página como está. A página nunca desenha um logotipo.
Só biblioteca padrão.
"""
import base64
import html
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ITEM = re.compile(r"^- \*\*([VMPNDA]\d+) · ([^*]+)\*\* ?(.*)$")
REF = re.compile(r"\s*\[(F\d+[^\]]*|[^\]]*\bF\d+\b[^\]]*)\](?!\()")
ORIGENS = [
    ("norma", "Cumpra. Se o pedido contrariar, não escreva."),
    ("decidida", "Cumpra, ou pergunte antes de contrariar."),
    ("observada", "Siga, se ninguém pediu outra coisa."),
    ("sugerida", "Só ofereça. Ninguém aprovou."),
]


def ler(texto):
    cab = {}
    m = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    if m:
        for linha in m.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                cab[k.strip()] = v.split(" #")[0].strip()
        texto = texto[m.end():]
    partes = re.split(r"^## (.+)$", texto, flags=re.M)
    secoes = {partes[i].strip(): partes[i + 1] for i in range(1, len(partes) - 1, 2)}
    itens = {}
    for nome, corpo in secoes.items():
        lista = []
        for linha in corpo.splitlines():
            m = ITEM.match(linha)
            if m:
                lista.append({"cod": m[1], "tipo": m[2].strip(), "txt": m[3], "sub": []})
            elif lista and re.match(r"\s+- ", linha):
                t = re.sub(r"^\s+- ", "", linha)
                r = re.match(r"([A-ZÁÉÍÓÚ][^:\"“]{1,22}):\s+(.*)", t)
                lista[-1]["sub"].append((r[1], r[2]) if r else ("", t))
            elif lista and re.match(r"\s+\S", linha):  # continuação da linha de cima
                if lista[-1]["sub"]:
                    k, v = lista[-1]["sub"][-1]
                    lista[-1]["sub"][-1] = (k, f"{v} {linha.strip()}")
                else:
                    lista[-1]["txt"] += " " + linha.strip()
        itens[nome] = lista
    return cab, partes[0], secoes, itens


def luz(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]


def contraste(a, b):
    a, b = sorted((luz(a), luz(b)), reverse=True)
    return (a + .05) / (b + .05)


def br(n):
    return f"{n:.1f}".replace(".", ",").removesuffix(",0")


def data_br(t):
    # datas dentro de endereços ficam como estão
    return re.sub(r"https?://[^\s)]+|\b(\d{4})-(\d{2})-(\d{2})\b",
                  lambda m: f"{m[3]}/{m[2]}/{m[1]}" if m[1] else m[0], t)


def classe(t):
    return re.sub(r"[^\w-]", "-", t)


class Pagina:
    def __init__(self, texto, pasta=None):
        self.pasta = pasta
        self.cab, self.topo, self.secoes, self.itens = ler(texto)
        self.codigos = {i["cod"] for l in self.itens.values() for i in l}
        self.fontes = []
        for linha in self.secoes.get("Fontes", "").splitlines():
            cel = [c.strip() for c in linha.strip().strip("|").split("|")]
            if re.fullmatch(r"F\d+", cel[0]):
                self.fontes.append((cel + [""] * 6)[:6])
                self.codigos.add(cel[0])
        self.cores = [self.cor(v) for i in self.itens.get("Visual", []) for k, v in i["sub"] if k == "Cor"]
        self.cores = [c for c in self.cores if c]
        self.tinta = self.cores[0][1] if self.cores else "#24262B"
        self.sobre = "#000000" if contraste(self.tinta, "#000000") >= contraste(self.tinta, "#FFFFFF") else "#FFFFFF"
        letra = next((v for i in self.itens.get("Visual", []) for k, v in i["sub"] if k == "Letra"), "")
        letra = letra.split("|")[0].strip()
        self.letra = letra if re.fullmatch(r"[A-Z0-9][\w .-]{1,40}", letra) else ""

    # texto
    def ligar(self, t):
        def um(m):
            return f'<a href="#{m[0]}">{m[0]}</a>' if m[0] in self.codigos else m[0]
        return re.sub(r"\b[VMPNDAF]\d+\b", um, t)

    def inline(self, t):
        t = html.escape(data_br(t), quote=False)
        # aspas curvas antes de criar qualquer tag, para nunca tocar em atributo
        t = re.sub(r'"([^"<>]+)"', r"“\1”", t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s\"]+)\)", r'<a href="\2" rel="noopener">\1</a>', t)
        partes = re.split(r"(<[^>]+>)", t)
        return "".join(p if p.startswith("<") else self.ligar(p) for p in partes)

    def separar(self, t):
        refs = [m[1] for m in REF.finditer(t)]
        limpo = re.sub(r"\s+([.,;])", r"\1", REF.sub("", t)).strip()
        return limpo, "; ".join(refs)

    def selo(self, i):
        return f'<span class="selo {classe(i["tipo"])}">{html.escape(i["tipo"])}</span>'

    def fonte(self, ref):
        return f'<p class="fonte">{self.inline(ref)}</p>' if ref else ""

    @staticmethod
    def cor(v):
        m = re.match(r"(.*?)\s*(#[0-9A-Fa-f]{6})\b\s*\|?\s*(.*)", v)
        return (m[1], m[2].upper(), m[3]) if m else None

    def imagem(self, v):
        tipos = {".svg": "svg+xml", ".png": "png", ".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}
        nome = v.split("|")[0].strip().strip("`")
        if not self.pasta or "://" in nome:
            return ""
        arq = (self.pasta / nome).resolve()
        if arq.suffix.lower() not in tipos or not arq.is_file() or not arq.is_relative_to(self.pasta.resolve()):
            return ""
        dado = base64.b64encode(arq.read_bytes()).decode()
        return f'<img src="data:image/{tipos[arq.suffix.lower()]};base64,{dado}" alt="Logotipo: {html.escape(nome)}">'

    # peças
    def amostras(self, i):
        out = []
        for k, v in i["sub"]:
            c = self.cor(v) if k == "Cor" else None
            if not c:
                continue
            nome, h, uso = c
            p, b = contraste(h, "#000000"), contraste(h, "#FFFFFF")
            linhas = "".join(
                f'<span style="color:{cor}"{" class=fraco" if r < 4.5 else ""}>Aa {br(r)}</span>'
                for cor, r in (("#000", p), ("#fff", b)) if r > 1.2
            )
            out.append(
                f'<li><button class="cor" style="background:{h};color:{"#000" if p >= b else "#fff"}" data-copia="{h}" '
                f'aria-label="Copiar {h}"><span class="aa">{linhas}</span><b>{h}</b></button>'
                f"<strong>{self.inline(nome)}</strong><small>{self.inline(uso)}</small></li>"
            )
        return f'<ul class="cores">{"".join(out)}</ul>' if out else ""

    def minimos(self, i):
        out = []
        for k, v in i["sub"]:
            m = re.match(r"(.*?)\s*(\d+) px\s*\|?\s*(.*)", v) if k == "Mínimo" else None
            if m:
                mm = f"; impresso, {html.escape(m[3])}" if m[3] else ""
                out.append(f'<li><i style="width:{int(m[2])}px"></i><span><b>{m[2]} px</b> {self.inline(m[1])}{mm}</span></li>')
        return f'<ul class="minimos">{"".join(out)}</ul>' if out else ""

    def regra(self, i, grande=False):
        txt, ref = self.separar(i["txt"])
        pares, notas, extra = "", "", ""
        for k, v in i["sub"]:
            if k in ("Cor", "Mínimo"):
                continue
            if k in ("Sim", "Não"):
                pares += f'<div class="{"sim" if k == "Sim" else "nao"}"><dt>{k}</dt><dd>{self.inline(v)}</dd></div>'
            elif k == "Letra":
                nome, _, uso = v.partition("|")
                nome = nome.strip()
                extra += f'<p class="letra">{self.inline(nome[:1].upper() + nome[1:])}</p><p class="nota">{self.inline(uso.strip())}</p>'
            elif k == "Arquivo" and self.imagem(v):
                extra += f'<p class="logo">{self.imagem(v)}</p>'
            else:
                rot = f"<b>{html.escape(k)}:</b> " if k else ""
                notas += f'<p class="nota">{rot}{self.inline(v)}</p>'
        extra += self.amostras(i) + self.minimos(i)
        if pares:
            pares = f'<dl class="pares">{pares}</dl>'
        return (
            f'<article class="regra {classe(i["tipo"])}{" grande" if grande else ""}" id="{i["cod"]}" data-o="{html.escape(i["tipo"])}">'
            f'<header><b>{i["cod"]}</b>{self.selo(i)}</header>'
            f'<div><p class="txt">{self.inline(txt)}</p>{pares}{extra}{notas}</div>{self.fonte(ref)}</article>'
        )

    def prova(self, i):
        txt, ref = self.separar(i["txt"])
        campos, vale = "", ""
        for k, v in i["sub"]:
            if k == "Conferir em":
                d = re.match(r"\d{4}-\d{2}-\d{2}", v)
                vale += (f'<p class="vale" data-conferir="{d[0]}">Conferir em {data_br(d[0])}, data sugerida</p>' if d
                         else f'<p class="vale">Conferir em {self.inline(v)}</p>')
                continue
            if k == "Vale até":
                d = re.match(r"\d{4}-\d{2}-\d{2}", v)
                vale += (f'<p class="vale" data-vale="{d[0]}">Vale até {data_br(d[0])}</p>' if d
                         else f'<p class="vale">{"Sem prazo" if v.startswith("sem prazo") else "Vale " + self.inline(v)}</p>')
            else:
                cl = ' class="junto"' if k == "Diga junto" else ""
                campos += f"<div{cl}><dt>{html.escape(k)}</dt><dd>{self.inline(v)}</dd></div>"
        return (
            f'<article class="prova {classe(i["tipo"])}" id="{i["cod"]}">'
            f'<header><b>{i["cod"]}</b>{self.selo(i)}{vale}</header>'
            f'<div><p class="txt">{self.inline(txt)}</p><dl>{campos}</dl></div>{self.fonte(ref)}</article>'
        )

    def livre(self, corpo):
        """Texto comum, listas com hífen e tabelas."""
        out, tab, lista = [], [], []
        for linha in corpo.splitlines() + [""]:
            if linha.startswith("|"):
                tab.append([c.strip() for c in linha.strip().strip("|").split("|")])
                continue
            if tab:
                corpo_t = [l for l in tab[1:] if not all(re.fullmatch(r":?-+:?", c) for c in l)]
                cab = "".join(f"<th>{self.inline(c)}</th>" for c in tab[0])
                lin = "".join("<tr>" + "".join(f'<td data-l="{html.escape(t)}">{self.inline(c)}</td>' for c, t in zip(l, tab[0])) + "</tr>" for l in corpo_t)
                out.append(f'<div class="tabela pratica"><table><thead><tr>{cab}</tr></thead><tbody>{lin}</tbody></table></div>')
                tab = []
            if linha.startswith("- "):
                lista.append(f"<li>{self.inline(linha[2:])}</li>")
                continue
            if lista:
                out.append(f'<ul class="pontos">{"".join(lista)}</ul>')
                lista = []
            if linha.startswith("### "):
                out.append(f"<h3>{self.inline(linha[4:])}</h3>")
            elif linha.strip():
                out.append(f'<p class="nota">{self.inline(linha.strip())}</p>')
        return "".join(out)

    def secao(self, nome, corpo, intro="", ident=""):
        if not corpo:
            return ""
        intro = f"<p>{intro}</p>" if intro else ""
        ident = ident or re.sub(r"\W+", "-", nome.lower())
        return f'<section id="{ident}"><div class="cab"><h2>{nome}</h2>{intro}</div>{corpo}</section>'

    def html(self):
        cab, it = self.cab, self.itens
        nome = html.escape(cab.get("marca", "Marca"))
        aviso = " ".join(l.lstrip("> ") for l in self.topo.splitlines() if l.startswith(">"))
        leia = self.secoes.get("Leia primeiro", "")
        paragrafos = [l for l in leia.splitlines() if l.strip() and not l.startswith("-")]
        abre = paragrafos[0] if paragrafos else ""
        mais = "".join(f'<p class="nota">{self.inline(l.strip())}</p>' for l in paragrafos[1:])
        pontos = "".join(f"<li>{self.inline(l[2:])}</li>" for l in leia.splitlines() if l.startswith("- "))

        regras = [i for s in ("Voz", "Mensagens", "Proibições", "Visual") for i in it.get(s, [])]
        total = len(regras) or 1
        barra = legenda = ""
        for o, faz in ORIGENS:
            n = sum(i["tipo"] == o for i in regras)
            if n:
                barra += f'<i class="{o}" style="flex-grow:{n}"></i>'
                legenda += (f'<button class="{o}" data-f="{o}" aria-pressed="false">'
                            f"<i></i><b>{n}</b><span>{o}</span><small>{faz}</small></button>")

        # quadro: uma regra de cada parte, de preferência as citadas em "Leia primeiro"
        citadas = re.findall(r"\b[VMPNDA]\d+\b", leia)

        def escolher(sec, *tipos):
            l = [i for i in it.get(sec, []) if not tipos or i["tipo"] in tipos]
            return next((i for i in l if i["cod"] in citadas), l[0] if l else None)

        def quadro(classe, i, corpo, titulo):
            return (f'<div class="q {classe}"><header><span>{titulo}</span><a href="#{i["cod"]}">{i["cod"]}</a>{self.selo(i)}</header>{corpo}</div>'
                    if i else "")

        def campo(i, k):
            return next((v for x, v in i["sub"] if x == k), "")

        def frase(i):
            return self.inline(self.separar(i["txt"])[0])

        kit = ""
        m = escolher("Mensagens", "decidida", "norma")
        if m:
            q = re.search(r'"([^"]+)"', m["txt"])
            kit += quadro("cartaz", m, f'<p>{html.escape(q[1]) if q else frase(m)}</p>', "Mensagem")
        dcor = next((i for i in it.get("Visual", []) if any(k == "Cor" for k, _ in i["sub"])), None)
        if dcor:
            fx = "".join(f'<li style="background:{h};color:{"#000" if contraste(h, "#000000") >= contraste(h, "#FFFFFF") else "#fff"}">'
                         f"<b>{html.escape(n)}</b><span>{h}</span></li>" for n, h, _ in self.cores[:6])
            kit += quadro("paleta", dcor, f"<ul>{fx}</ul>", "Cores")
        dlogo = next((i for i in it.get("Visual", []) if self.imagem(campo(i, "Arquivo"))), None)
        if dlogo:
            kit += quadro("marca", dlogo, f'<p class="logo">{self.imagem(campo(dlogo, "Arquivo"))}</p>', "Logotipo")
        v = escolher("Voz", "norma", "decidida", "observada")
        if v:
            sim, nao = campo(v, "Sim"), campo(v, "Não")
            c = f'<p class="txt">{frase(v)}</p>'
            if sim or nao:
                c += '<dl class="pares">' + "".join(
                    f'<div class="{cl}"><dt>{r}</dt><dd>{self.inline(x)}</dd></div>' for cl, r, x in (("sim", "Sim", sim), ("nao", "Não", nao)) if x) + "</dl>"
            kit += quadro("", v, c, "Voz")
        p = escolher("Provas", "com recorte", "liberada")
        if p:
            j = campo(p, "Diga junto")
            c = f'<p class="txt">{frase(p)}</p>' + (f'<dl><div class="junto"><dt>Diga junto</dt><dd>{self.inline(j)}</dd></div></dl>' if j else "")
            kit += quadro("dito", p, c, "Prova")
        n = escolher("Proibições")
        if n:
            kit += quadro("nunca", n, f'<p class="txt">{frase(n)}</p>', "Nunca")
        ab = it.get("Em aberto", [])
        a = next((i for i in ab if any(k == "Cor" for k, _ in i["sub"])), None) or escolher("Em aberto", "conflito") or escolher("Em aberto")
        if a:
            duas = [self.cor(x) for k, x in a["sub"] if k == "Cor"]
            c = ('<div class="briga">' + "".join(f'<i style="background:{x[1]};color:{"#000" if contraste(x[1], "#000000") >= contraste(x[1], "#FFFFFF") else "#fff"}"><span>{x[1]}</span></i>' for x in duas if x) + "</div>") if duas else (
                f'<dl><div class="junto"><dt>Por enquanto</dt><dd>{self.inline(campo(a, "Por enquanto"))}</dd></div></dl>' if campo(a, "Por enquanto") else "")
            kit += quadro("aberto", a, f'<p class="txt">{frase(a)}</p>{c}', "Em aberto")
        if kit:
            kit = f'<div class="kit">{kit}</div>'

        vis = it.get("Visual", [])
        tem = lambda i, k: any(x == k for x, _ in i["sub"])
        cores = "".join(self.regra(i) for i in vis if tem(i, "Cor"))
        letra = "".join(self.regra(i) for i in vis if tem(i, "Letra") and not tem(i, "Cor"))
        logo = "".join(self.regra(i) for i in vis if not tem(i, "Letra") and not tem(i, "Cor"))
        usa = "".join(self.prova(i) for i in it.get("Provas", []) if i["tipo"] in ("liberada", "com recorte"))
        nao = "".join(self.prova(i) for i in it.get("Provas", []) if i["tipo"] not in ("liberada", "com recorte"))
        provas = (f'<div class="grupo"><h3>Pode dizer</h3>{usa}</div>' if usa else "") + (
            f'<div class="grupo"><h3>Ainda não</h3>{nao}</div>' if nao else "")
        fontes = "".join(
            f'<tr id="{f[0]}"><td>{f[0]}</td><td>{self.inline(f[1])}</td><td>{self.inline(f[2])}</td>'
            f"<td>{self.inline(f[3])}</td><td>{self.inline(f[4])}</td><td>{self.inline(f[5])}</td></tr>" for f in self.fontes)
        fontes = ('<div class="tabela"><table><thead><tr><th>Código</th><th>O que é</th><th>Tipo</th><th>Data</th><th>Onde</th>'
                  f"<th>Lida em</th></tr></thead><tbody>{fontes}</tbody></table></div>") if fontes else ""

        # parágrafos sem código, como "Nada definido ainda." ou "Fora também, por causa de Provas: ..."
        def soltas(sec):
            return self.livre("\n".join(l for l in self.secoes.get(sec, "").splitlines() if re.match(r"[^\s-]", l)))

        conhecidas = {"Leia primeiro", "Voz", "Mensagens", "Provas", "Proibições", "Visual", "Na prática", "Em aberto", "Fontes"}
        extras = [self.secao(html.escape(n), self.livre(c)) for n, c in self.secoes.items() if n not in conhecidas]
        S = self.secao
        blocos = [
            S("Cores", cores, "Clique em uma cor para copiar o valor. Ao lado de Aa está o contraste do texto preto e do branco. Riscado: abaixo de 4,5, o mínimo da WCAG para texto comum."),
            S("Letra", letra),
            S("Logotipo", logo + soltas("Visual"), "As linhas mostram a menor largura permitida, em tamanho real na tela."
              if any(tem(i, "Mínimo") for i in vis) else ""),
            S("Voz", "".join(self.regra(i) for i in it.get("Voz", [])) + soltas("Voz")),
            S("Mensagens", "".join(self.regra(i, True) for i in it.get("Mensagens", [])) + soltas("Mensagens")),
            S("Provas", provas + soltas("Provas"), "O que a marca pode afirmar, com o limite de cada frase."),
            S("Proibições", "".join(self.regra(i) for i in it.get("Proibições", [])) + soltas("Proibições"), ident="proibicoes"),
            S("Na prática", self.livre(self.secoes.get("Na prática", "")), ident="na-pratica"),
            *extras,
            S("Em aberto", "".join(self.regra(i) for i in it.get("Em aberto", [])) + soltas("Em aberto"), "Onde as fontes discordam ou faltam. Até alguém decidir, vale o “por enquanto”."),
            S("Fontes", fontes),
        ]
        menu = "".join(f'<a href="#{m[1]}">{m[2]}</a>' for b in blocos for m in [re.match(r'<section id="([^"]+)"><div class="cab"><h2>([^<]+)', b)] if m)
        sit = cab.get("situacao", "rascunho")
        estado = f"Aprovado por {html.escape(data_br(cab.get('aprovado_por', '')))}" if sit == "aprovado" else "Rascunho, ninguém aprovou ainda"
        letra_css = f'"{self.letra}",' if self.letra else ""
        return MOLDE.replace("%TINTA%", self.tinta).replace("%SOBRE%", self.sobre).replace("%LETRA%", letra_css).replace(
            "%CORPO%",
            f'<div class="topo"><span>MARCA.md</span><span>{estado}. Atualizado em {data_br(cab.get("atualizado_em", ""))}</span></div>'
            f'<div class="capa"><h1>{nome}</h1><div><p class="abre">{self.inline(abre)}</p>'
            f'{f"<p class=aviso>{self.inline(aviso)}</p>" if aviso else ""}</div></div>{kit}'
            f'<div class="peso"><h2>De onde vêm as {total} regras</h2><div class="barra">{barra}</div><div class="legenda">{legenda}</div>'
            f'<p id="filtro" aria-live="polite">Clique em uma origem para ver só as regras dela.</p>'
            f'{f"<details><summary>Como ler este arquivo</summary><ul>{pontos}</ul>{mais}</details>" if pontos or mais else ""}</div>'
            f'<nav>{menu}</nav>{"".join(blocos)}',
        ).replace("%TITULO%", f"{nome}, em uma página")


MOLDE = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%TITULO%</title>
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#141517);--ink:light-dark(#17181b,#f1f1ef);--sec:light-dark(#62656c,#a3a6ad);--lin:light-dark(#e4e5e7,#2d2f33);--leve:light-dark(#f6f6f5,#1c1e21);--marca:%TINTA%;--sobre:%SOBRE%}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:24px}
body{margin:0 auto;padding:0 clamp(16px,5vw,56px) 96px;max-width:1200px;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,-apple-system,"SF Pro Text","Segoe UI",Roboto,sans-serif;overflow-x:clip}
h1,h2,h3,p,ul,dl,dd,figure{margin:0;padding:0}ul{list-style:none}b,strong,h3{font-weight:600}
a{color:inherit;text-decoration-color:var(--lin);text-underline-offset:3px}a:hover{text-decoration-color:currentColor}
:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
code{font-size:.92em}
.topo{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 24px;padding:24px 0;font-size:14px;color:var(--sec)}
.topo span:first-child{color:var(--ink);font-weight:600}
.capa{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:24px clamp(32px,6vw,88px);align-items:end;padding:clamp(24px,4vw,56px) 0 clamp(32px,4vw,56px)}
h1{font-size:clamp(56px,9vw,112px);line-height:.95;font-weight:500;letter-spacing:-.04em;overflow-wrap:anywhere}
.abre{font-size:19px;line-height:1.5;max-width:34em}
.aviso{margin-top:14px;font-size:14px;color:var(--sec);max-width:46em}
.kit{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:16px}
.q{grid-column:span 4;background:var(--leve);padding:22px 24px 26px;display:flex;flex-direction:column;gap:20px;min-height:260px}
.q header{display:flex;align-items:center;gap:10px;font-size:14px}.q header span:first-child{margin-right:auto;color:var(--sec)}
.q .txt{font-size:20px;line-height:1.35}.q .pares,.q dl{margin-top:auto;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px 20px;font-size:15px;line-height:1.45}
.q.dito dl,.q.aberto dl{display:block}.q.aberto .junto{background:var(--leve)}.q .junto{background:var(--bg);padding:10px 14px}.q dt{font-size:13px;color:var(--sec)}.q dd{margin:0}
.q.cartaz,.q.paleta{grid-column:span 6;min-height:clamp(280px,30vw,380px)}
.q.cartaz{background:var(--marca);color:var(--sobre)}.q.cartaz header span:first-child{color:inherit}.q.cartaz .selo{background:none;border-color:currentColor;color:inherit}
.q.cartaz p{margin-top:auto;font:500 clamp(40px,6vw,76px)/1 %LETRA%Inter,-apple-system,"Segoe UI",sans-serif;letter-spacing:-.035em;text-wrap:balance}
.q.paleta{padding:0;gap:0;background:none}.q.paleta header{padding:22px 24px;background:var(--leve)}
.q.paleta ul{flex:1;display:flex}.q.paleta li{flex:1 1 0;padding:18px 14px;display:flex;flex-direction:column;justify-content:flex-end;font-size:14px;line-height:1.35}.q.paleta li:first-child{flex-grow:2}.q.paleta b{font-weight:500}
@media(min-width:861px){.q.aberto{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:0;gap:20px 40px}.q.aberto header{grid-column:1/-1}.kit:has(.marca) :is(.cartaz,.paleta,.marca){grid-column:span 4}}
.q.aberto{outline:1.5px dashed var(--sec);outline-offset:-1.5px;background:none}.q.nunca .txt{font-size:23px;line-height:1.28;letter-spacing:-.012em}
.briga{margin-top:auto;display:flex}.briga i{flex:1;height:72px;padding:10px 12px;font-style:normal;font-size:13px;display:flex;align-items:flex-end}
.logo{margin:auto 0}.logo img{display:block;width:100%;max-width:320px;height:140px;object-fit:contain;margin:auto}.regra .logo{margin-top:20px}.regra .logo img{margin:0;object-position:left}
h2{font-size:28px;line-height:1.15;font-weight:500;letter-spacing:-.02em}
.peso{padding-top:clamp(56px,8vw,104px)}
.barra{display:flex;gap:4px;margin-top:28px}.barra i{flex:1 1 0;height:40px}.legenda i{width:14px;height:14px;align-self:center}
.peso i{border:1.5px solid var(--ink)}.peso .norma i,i.norma{background:var(--ink)}.peso .decidida i,i.decidida{background:color-mix(in srgb,var(--ink) 16%,transparent)}.peso .observada i,.peso i.observada{border-style:dashed}.peso .sugerida i,.peso i.sugerida{border-style:dotted;border-color:var(--sec)}
.legenda{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px 24px;margin-top:20px}
.legenda button{min-height:44px;padding:0;background:none;border:0;color:inherit;font:inherit;text-align:left;cursor:pointer;display:grid;grid-template-columns:auto auto 1fr;gap:0 9px;align-items:baseline;align-content:start}
.legenda b{font-size:26px;font-weight:500;line-height:1}.legenda small{grid-column:1/-1;margin-top:8px;font-size:14px;line-height:1.4;color:var(--sec);max-width:24em}
.legenda button[aria-pressed=true] span{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:2px}
#filtro{margin-top:16px;font-size:14px;color:var(--sec)}#filtro button{font:inherit;color:var(--ink);background:none;border:0;padding:12px 4px;margin:-12px 0;text-decoration:underline;cursor:pointer}
details{margin-top:20px;font-size:15px;color:var(--sec)}summary{cursor:pointer;padding:10px 0;color:var(--ink)}details ul{display:grid;gap:10px;max-width:44em;padding:6px 0}details strong{color:var(--ink)}
nav{display:flex;gap:4px 22px;overflow-x:auto;margin-top:64px;border-bottom:1px solid var(--lin);font-size:15px}nav a{flex:none;padding:12px 0;text-decoration:none;color:var(--sec)}nav a:hover{color:var(--ink)}
section{padding-top:clamp(56px,8vw,104px)}
.cab{margin-bottom:24px}.cab p{margin-top:8px;color:var(--sec);max-width:44em;font-size:15px}
.regra,.prova{display:grid;grid-template-columns:132px minmax(0,1fr) 150px;gap:8px 32px;padding:24px 0;border-top:1px solid var(--lin)}
.regra header,.prova header{display:flex;flex-direction:column;align-items:flex-start;gap:8px;font-size:14px}
.selo{font-size:13px;line-height:1;padding:5px 9px;border:1.5px solid var(--ink);border-radius:3px;white-space:nowrap}
.selo.norma,.selo.liberada{background:var(--ink);color:var(--bg)}.selo.decidida,.selo.com-recorte{background:color-mix(in srgb,var(--ink) 9%,transparent)}
.selo.observada,.selo.conflito{border-style:dashed}.selo.sugerida,.selo.lacuna,.selo.vencida,.selo.sem-prova{border-style:dotted;border-color:var(--sec);color:var(--sec)}
.txt{font-size:18px;line-height:1.45;max-width:38em;text-wrap:pretty}.sugerida .txt,.vencida .txt,.sem-prova .txt{color:var(--sec)}
.grande .txt{font-size:clamp(20px,2.4vw,26px);line-height:1.3;letter-spacing:-.012em}
.fonte{font-size:13px;line-height:1.5;color:var(--sec);padding-top:3px}
.nota{margin-top:10px;font-size:15px;color:var(--sec);max-width:44em}.nota b{color:var(--ink);font-weight:500}
.pares{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px 32px;margin-top:16px;max-width:760px}
.pares dt,.prova dt{font-size:13px;color:var(--sec)}.pares .sim{border-top:2px solid var(--ink);padding-top:8px}.pares .nao{border-top:2px dotted var(--sec);padding-top:8px;color:var(--sec)}
.cores{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:24px 16px;margin-top:20px}
.cores strong,.cores small{display:block}.cores strong{margin-top:12px;font-weight:500}.cores small{font-size:14px;color:var(--sec);line-height:1.4}
.cor{width:100%;height:190px;border:0;padding:18px;font:inherit;text-align:left;cursor:pointer;display:flex;flex-direction:column;justify-content:space-between;box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--ink) 14%,transparent)}
.cor .aa{display:flex;gap:18px;font-size:16px;font-weight:600}.cor .fraco{font-weight:400;text-decoration:line-through;text-decoration-thickness:1px}.cor b{font-size:20px;font-weight:500}
.minimos{margin-top:20px;display:grid;gap:18px;font-size:15px}.minimos i{display:block;max-width:100%;height:14px;margin-bottom:6px;border:solid var(--ink);border-width:0 1.5px;background:linear-gradient(var(--ink),var(--ink)) center/100% 1.5px no-repeat}.minimos b{font-weight:600}
.letra{margin-top:14px;font:500 clamp(28px,4vw,44px)/1.1 %LETRA%Inter,-apple-system,"Segoe UI",sans-serif;letter-spacing:-.02em}
.grupo+.grupo{margin-top:56px}h3{font-size:17px;margin-bottom:14px}
.prova .txt{font-size:20px;line-height:1.35}.prova dl{display:grid;gap:10px;margin-top:14px;max-width:46em;font-size:15px}.prova dd{color:var(--sec)}
.prova .junto{background:var(--leve);padding:10px 14px}.prova .junto dd{color:var(--ink)}
.vale{font-size:13px;line-height:1.4;color:var(--sec)}
.nota+.pontos{margin-top:14px}.pontos+*{margin-top:28px}.pratica table{font-size:16px}.pratica+*{margin-top:28px}.pontos{display:grid;gap:10px;max-width:46em}.pontos li{padding-left:18px;text-indent:-18px}.pontos li::before{content:"–";display:inline-block;width:18px;text-indent:0;color:var(--sec)}
.tabela{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.45}th{font-weight:500;color:var(--sec);text-align:left}th,td{padding:12px 20px 12px 0;border-top:1px solid var(--lin);vertical-align:top}td:nth-child(2){min-width:220px}
:target{background:var(--leve);box-shadow:0 0 0 12px var(--leve)}
[hidden]{display:none!important}
@media(max-width:860px){.capa{grid-template-columns:minmax(0,1fr);align-items:start}.legenda{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.q{grid-column:span 6;min-height:220px}.q.paleta ul{flex-direction:column}.q.paleta li,.q.paleta li:first-child{flex:1 0 auto;padding:14px 24px;flex-direction:row;justify-content:space-between;align-items:center;gap:12px}
.regra,.prova{grid-template-columns:minmax(0,1fr);gap:12px}.regra header,.prova header{flex-direction:row;align-items:center;flex-wrap:wrap}.fonte{padding:0}.cor{height:150px}
table,tbody,tr,td{display:block}thead{display:none}tr{padding:14px 0;border-top:1px solid var(--lin)}td{border:0;padding:2px 0}#fontes td:nth-child(3)::before{content:"Tipo: "}#fontes td:nth-child(4)::before{content:"Data: "}#fontes td:nth-child(6)::before{content:"Lida em "}.pratica td::before{content:attr(data-l) ": ";color:var(--sec)}}
@media(max-width:620px){.q,.q.cartaz,.q.paleta{grid-column:1/-1;min-height:0}.q.cartaz{min-height:280px}}
@media print{nav,#filtro{display:none}body{max-width:none}.regra,.prova{break-inside:avoid}*{print-color-adjust:exact;-webkit-print-color-adjust:exact}}
</style></head><body>
%CORPO%
<script>{
const $=(s,e=document)=>[...e.querySelectorAll(s)],aviso=document.getElementById('filtro'),dica=aviso.textContent;let atual='';
const filtrar=o=>{atual=o===atual?'':o;$('.legenda button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.f===atual));
$('.regra[data-o]').forEach(r=>r.hidden=!!atual&&r.dataset.o!==atual);
$('section').forEach(s=>s.hidden=!!atual&&!$('.regra:not([hidden])',s).length);
$('nav a').forEach(a=>a.hidden=document.getElementById(a.hash.slice(1)).hidden);
aviso.textContent=atual?'Mostrando só as regras de origem '+atual+'. ':dica;
if(atual){const b=document.createElement('button');b.textContent='Ver tudo';b.onclick=()=>filtrar(atual);aviso.append(b)}};
$('.legenda button').forEach(b=>b.onclick=()=>filtrar(b.dataset.f));
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&atual&&document.getElementById(a.hash.slice(1))?.closest('[hidden]'))filtrar(atual)},true);
$('[data-copia]').forEach(b=>b.onclick=()=>{const t=b.querySelector('b'),v=b.dataset.copia;navigator.clipboard?.writeText(v).then(()=>{t.textContent='Copiado';setTimeout(()=>t.textContent=v,1200)}).catch(()=>{})});
const h=new Date(),hoje=Date.UTC(h.getFullYear(),h.getMonth(),h.getDate());
$('[data-vale]').forEach(p=>{const dias=Math.round((Date.parse(p.dataset.vale)-hoje)/864e5);
if(dias<0){p.textContent=p.textContent.replace('Vale até','Venceu em')+'. Não use.';p.style.color='var(--ink)'}
else p.append(dias===0?', vence hoje':dias===1?', falta 1 dia':', faltam '+dias+' dias')});
$('[data-conferir]').forEach(p=>{const dias=Math.round((Date.parse(p.dataset.conferir)-hoje)/864e5);
if(dias<0){p.textContent=p.textContent.replace('Conferir em','Conferir desde')+'. Use só com mês e ano.';p.style.color='var(--ink)'}
else p.append(dias===0?', é hoje':dias===1?', falta 1 dia':', faltam '+dias+' dias')});
}</script></body></html>
"""


class Conferencia(HTMLParser):
    """Lê a página pronta e aponta link quebrado e atributo malformado."""

    def __init__(self):
        super().__init__()
        self.links, self.ids, self.erros = [], [], []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if re.search("[“”]", k + ("" if k in ("alt", "aria-label", "content") else v or "")):
                self.erros.append(f"<{tag}>: aspas curvas no atributo {k}")
            if k == "id":
                self.ids.append(v)
            if k == "href":
                self.links.append(v or "")


def conferir(pagina, texto):
    c = Conferencia()
    c.feed(pagina)
    for h in c.links:
        if h.startswith("#"):
            if h[1:] not in c.ids:
                c.erros.append(f"link interno sem destino: {h}")
        elif not re.fullmatch(r"https?://[^\s\"<>“”]+", h):
            c.erros.append(f"endereço malformado: {h}")
    c.erros += [f"id repetido: {i}" for i in sorted(set(c.ids)) if c.ids.count(i) > 1]
    tabela = texto.split("\n## Fontes", 1)[-1]
    for u in re.findall(r"\]\((https?://[^)\s]+)\)", tabela):
        if u not in c.links:
            c.erros.append(f"fonte sem link na página: {u}")
    return c.erros


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    entrada = Path(argv[0])
    saida = Path(argv[1]) if len(argv) > 1 else entrada.with_suffix(".html")
    texto = entrada.read_text(encoding="utf-8")
    pagina = Pagina(texto, entrada.parent).html()
    erros = conferir(pagina, texto)
    if erros:
        print("\n".join(f"ERRO: {e}" for e in erros))
        return 1
    saida.write_text(pagina, encoding="utf-8")
    print(f"Página pronta: {saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

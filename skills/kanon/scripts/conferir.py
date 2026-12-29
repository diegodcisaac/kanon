#!/usr/bin/env python3
"""Confere a estrutura de um MARCA.md (formato marca-md 0.2).

Uso: python3 conferir.py MARCA.md [--hoje AAAA-MM-DD]

Acha regra sem fonte, fonte inexistente ou sem uso, prova sem validade ou
vencida, proibição sem norma nem decisão e código repetido. Não lê as fontes:
se a fonte diz mesmo aquilo, só uma pessoa ou uma IA que a abra pode dizer.
Só biblioteca padrão. Sai com 1 se houver erro, 0 se houver só avisos.
"""
import datetime as dt
import re
import sys
from pathlib import Path

SECOES = ["Leia primeiro", "Voz", "Mensagens", "Provas", "Proibições", "Em aberto", "Fontes"]
ORDEM = SECOES[:5] + ["Visual", "Na prática"] + SECOES[5:]
ORIGENS = {"norma", "decidida", "observada", "sugerida"}
SITUACOES = {"liberada", "com recorte", "vencida", "sem prova"}
ABERTOS = {"conflito", "lacuna"}
LETRA = {"Voz": "V", "Mensagens": "M", "Provas": "P", "Proibições": "N", "Visual": "D", "Em aberto": "A"}
ITEM = re.compile(r"^- \*\*([VMPNDA])(\d+) · ([^*]+)\*\* ?(.*)$")
LIMITE = {"Voz": 12, "Mensagens": 6, "Provas": 10, "Proibições": 8, "Visual": 10}
PALAVRAS = 1500


def data(txt):
    m = re.search(r"\d{4}-\d{2}-\d{2}", txt or "")
    try:
        return dt.date.fromisoformat(m.group()) if m else None
    except ValueError:
        return None


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    hoje = dt.date.today()
    if "--hoje" in argv:
        hoje = dt.date.fromisoformat(argv[argv.index("--hoje") + 1])
    texto = Path(argv[0]).read_text(encoding="utf-8")
    erros, avisos = [], []

    cab = re.match(r"^---\n(.*?)\n---\n", texto, re.S)
    campos = {}
    if not cab:
        erros.append("falta o cabeçalho entre ---")
    else:
        for linha in cab.group(1).splitlines():
            if ":" in linha:
                k, v = linha.split(":", 1)
                campos[k.strip()] = v.split(" #")[0].strip()
        for k in ("marca", "formato", "situacao", "atualizado_em", "revisar_em"):
            if not campos.get(k):
                erros.append(f"cabeçalho: falta {k}")
        if campos.get("situacao") not in ("rascunho", "aprovado"):
            erros.append("cabeçalho: situacao precisa ser rascunho ou aprovado")
        if campos.get("situacao") == "aprovado" and not campos.get("aprovado_por"):
            erros.append("cabeçalho: aprovado sem aprovado_por")
        rev = data(campos.get("revisar_em"))
        if rev and rev < hoje:
            avisos.append(f"passou da data de revisar ({rev})")

    partes = re.split(r"^## (.+)$", texto, flags=re.M)
    secoes = {partes[i].strip(): partes[i + 1] for i in range(1, len(partes) - 1, 2)}
    ordem = [s for s in secoes if s in ORDEM]
    for s in SECOES:
        if s not in secoes:
            erros.append(f"falta a seção {s}")
    for s in secoes:
        perto = next((o for o in ORDEM if s != o and s.lower().startswith(o.lower())), None)
        if perto:
            erros.append(f"seção '{s}': o título precisa ser só '{perto}'")
    if ordem != [s for s in ORDEM if s in secoes]:
        avisos.append("seções fora da ordem do formato")

    fontes = {}
    for linha in secoes.get("Fontes", "").splitlines():
        cel = [c.strip() for c in linha.strip().strip("|").split("|")]
        if re.fullmatch(r"F\d+", cel[0] if cel else ""):
            if cel[0] in fontes:
                erros.append(f"{cel[0]}: fonte repetida")
            if len(cel) < 6 or not all(cel[:6]):
                erros.append(f"{cel[0]}: linha da tabela incompleta")
            fontes[cel[0]] = (cel + [""] * 6)[:6]

    vistos, contagem, por_secao = set(), {}, {}
    for sec, letra in LETRA.items():
        blocos, atual = [], None
        for linha in secoes.get(sec, "").splitlines():
            if linha.startswith("- "):
                atual = [linha]
                blocos.append(atual)
            elif atual is not None and linha.startswith("  "):
                atual.append(linha)
        for bl in blocos:
            m = ITEM.match(bl[0])
            if not m:
                erros.append(f"{sec}: item fora do formato: {bl[0][:60]}")
                continue
            cod, tipo, resto = m.group(1) + m.group(2), m.group(3).strip(), m.group(4)
            corpo = "\n".join(bl)
            if cod in vistos:
                erros.append(f"{cod}: código repetido")
            vistos.add(cod)
            if m.group(1) != letra:
                erros.append(f"{cod}: código de outra seção em {sec}")
            contagem[tipo] = contagem.get(tipo, 0) + 1
            por_secao[sec] = por_secao.get(sec, 0) + 1
            validos = SITUACOES if sec == "Provas" else ABERTOS if sec == "Em aberto" else ORIGENS
            if tipo not in validos:
                erros.append(f"{cod}: '{tipo}' não vale em {sec}")
            citadas = re.findall(r"\bF\d+\b", " ".join(re.findall(r"\[([^\]]*)\]", corpo)))
            na_linha = re.findall(r"\bF\d+\b", " ".join(re.findall(r"\[([^\]]*)\]", resto)))
            if not na_linha and sec != "Em aberto":
                erros.append(f"{cod}: sem fonte na primeira linha")
            for f in set(citadas):
                if f not in fontes:
                    erros.append(f"{cod}: cita {f}, que não está em Fontes")
            if tipo in ("decidida", "norma", "liberada") and na_linha and all(
                fontes.get(f, [""] * 6)[5].lower() == "não lida" for f in na_linha
            ):
                erros.append(f"{cod}: {tipo} apoiada só em fonte não lida")
            tipos = {fontes[f][2].lower() for f in na_linha if f in fontes}
            if tipo == "norma" and tipos and "norma" not in tipos:
                erros.append(f"{cod}: norma sem nenhuma fonte do tipo norma")
            if tipo == "decidida" and tipos and tipos <= {"dedução", "peças publicadas", "dado"}:
                erros.append(f"{cod}: decidida sem documento nem fala")
            if tipo == "observada" and not re.search(r"\d+ (de|em) \d+|três|duas|dois|todas", corpo):
                avisos.append(f"{cod}: observada sem contagem")
            if sec == "Proibições" and tipo not in ("norma", "decidida"):
                erros.append(f"{cod}: proibição precisa ser norma ou decidida")
            if sec == "Provas" and tipo in ("liberada", "com recorte"):
                val = re.search(r"Vale até:\s*(.+)", corpo)
                conf = re.search(r"Conferir em:\s*(.+)", corpo)
                if conf and not data(conf.group(1)):
                    erros.append(f"{cod}: 'Conferir em:' precisa de uma data")
                elif conf and data(conf.group(1)) < hoje:
                    avisos.append(f"{cod}: passou de {data(conf.group(1))}; confira o dado ou use com mês e ano")
                if not val:
                    if not conf:
                        erros.append(f"{cod}: falta 'Vale até:' ou 'Conferir em:'")
                elif data(val.group(1)):
                    if data(val.group(1)) < hoje:
                        erros.append(f"{cod}: o prazo da fonte acabou em {data(val.group(1))}; passe para vencida")
                elif not re.search(r"enquanto valer F\d+|sem prazo", val.group(1)):
                    erros.append(f"{cod}: 'Vale até:' precisa de data, 'enquanto valer F' ou 'sem prazo'")
                elif "sem prazo" in val.group(1) and not re.search(r"\d{4}", re.sub(r"\[[^\]]*\]", "", resto) + "".join(re.findall(r"Diga junto:(.*)", corpo))):
                    avisos.append(f"{cod}: 'sem prazo' pede o ano na frase ou em 'Diga junto:'")
                if tipo == "com recorte" and "Diga junto:" not in corpo:
                    erros.append(f"{cod}: com recorte sem 'Diga junto:'")
            for linha in bl[1:]:
                if re.match(r"\s+- Cor:", linha) and not re.search(r"#[0-9A-Fa-f]{6}\b", linha):
                    erros.append(f"{cod}: 'Cor:' sem valor como #1A4FD6")
                if re.match(r"\s+- Mínimo:", linha) and not re.search(r"\d+ px", linha):
                    erros.append(f"{cod}: 'Mínimo:' sem largura em px")
            if sec == "Em aberto" and "Por enquanto:" not in corpo:
                erros.append(f"{cod}: falta 'Por enquanto:'")

    # códigos citados no meio do texto; fora do que está entre aspas ou crases
    limpo = re.sub(r'"[^"\n]*"|`[^`\n]*`|\(https?://[^)\s]*\)', "", re.split(r"^## ", texto, maxsplit=1, flags=re.M)[-1])
    for c in sorted(set(re.findall(r"\b[VMPNDAF]\d+\b", limpo)) - vistos - set(fontes)):
        if not any(c in e for e in erros):
            (erros if re.search(rf"enquanto valer {c}\b", limpo) else avisos).append(f"{c}: citado, e não existe no arquivo")

    corpo_todo = re.split(r"^## Fontes$", texto, flags=re.M)[0]
    for f in fontes:
        if not re.search(rf"\b{f}\b", corpo_todo):
            avisos.append(f"{f}: fonte que nenhuma regra cita")
    for sec, maximo in LIMITE.items():
        if por_secao.get(sec, 0) > maximo:
            avisos.append(f"{sec}: {por_secao[sec]} itens; acima de {maximo}, pouca gente segue")
    visual = len(secoes.get("Visual", "").split())
    n = len(corpo_todo.split()) - visual
    if n > PALAVRAS:
        avisos.append(f"{n} palavras antes de Fontes, sem contar o Visual; o alvo é {PALAVRAS}")

    for e in erros:
        print("ERRO:", e)
    for a in avisos:
        print("aviso:", a)
    resumo = ", ".join(f"{n} {t}" for t, n in sorted(contagem.items(), key=lambda x: -x[1]))
    print(f"{len(erros)} erro(s), {len(avisos)} aviso(s). {resumo or 'nenhum item'}. {len(fontes)} fonte(s).")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

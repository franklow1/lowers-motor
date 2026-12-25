# -*- coding: utf-8 -*-
"""LOWERS · arma los TOP tipo Reddit leyendo los corazones de cada canal."""
from api import req, load, GUILD
from datetime import datetime, timezone

C = load("channels.json")
VOTO = "❤️"

TOPS = [
  # (canal de origen, canal del top, titulo, cuantos, texto si esta vacio)
  ("memes-de-frank", "los-mejores-memes", "🏅  LOS MEJORES MEMES", 10,
   "Todavia no hay memes. Sube el tuyo y aparece aca."),
  ("preguntame", "preguntas-mas-votadas", "🔥  LAS PREGUNTAS MAS VOTADAS", 10,
   "Todavia no hay preguntas. Deja la tuya y aparece aca."),
  ("ideas-para-videos", "⭐・ideas-mas-votadas", "⭐  LAS IDEAS MAS VOTADAS", 10,
   "Todavia no hay ideas. Propon la tuya y aparece aca."),
]

def votos(msg):
    n = 0
    for r in msg.get("reactions", []):
        e = r["emoji"]["name"]
        if e in (VOTO, "❤", "❤️", "❤"):
            n = max(n, r["count"] - 1)   # el corazon que pone el bot no cuenta
    return n

def corto(msg, limite=70):
    t = (msg.get("content") or "").replace("\n", " ").strip()
    if not t and msg.get("attachments"):
        t = msg["attachments"][0]["filename"]
    if not t:
        t = "(sin texto)"
    return t[:limite] + ("…" if len(t) > limite else "")

def link(msg, cid):
    return f"https://discord.com/channels/{GUILD}/{cid}/{msg['id']}"

for origen, destino, titulo, cuantos, vacio in TOPS:
    oid, did = C[origen], C[destino]
    msgs = req("GET", f"/channels/{oid}/messages?limit=100") or []
    cands = [m for m in msgs if not m["author"].get("bot") and votos(m) > 0]
    cands.sort(key=lambda m: (-votos(m), m["id"]))
    top = cands[:cuantos]

    hora = datetime.now(timezone.utc).strftime("%d-%m a las %H:%M UTC")
    lineas = [f"# {titulo}", ""]
    if not top:
        lineas += [vacio, "", f"-# Se actualiza solo · {hora}"]
    else:
        medallas = ["🥇", "🥈", "🥉"]
        for i, m in enumerate(top):
            pos = medallas[i] if i < 3 else f"`{i+1}.`"
            autor = f"<@{m['author']['id']}>"
            lineas.append(f"{pos}  **{votos(m)}** ❤️ · {autor}")
            lineas.append(f"> {corto(m)}  ·  [ver]({link(m, oid)})")
        lineas += ["", f"-# Se actualiza solo · ultima vez el {hora}"]
    texto = "\n".join(lineas)

    # editar el mensaje del bot si ya existe, si no crearlo y fijarlo
    previos = req("GET", f"/channels/{did}/messages?limit=20") or []
    mio = next((m for m in previos if m["author"]["id"] == "1585845727974924351"
                and m["content"].startswith(f"# {titulo}")), None)
    if mio:
        req("PATCH", f"/channels/{did}/messages/{mio['id']}", {"content": texto})
        print(f"actualizado: {destino} ({len(top)} en el top)")
    else:
        m = req("POST", f"/channels/{did}/messages", {"content": texto})
        try:
            req("PUT", f"/channels/{did}/pins/{m['id']}", None, reason="Top")
        except RuntimeError:
            pass
        print(f"creado: {destino} ({len(top)} en el top)")

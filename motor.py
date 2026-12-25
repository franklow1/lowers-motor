#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""LOWERS · el motor del servidor.

Cada vuelta hace tres cosas:
  1. Rehace los TOP tipo Reddit, ordenados por corazones.
  2. Suma el LOW SCORE de cada uno (corazones recibidos y mensajes).
  3. Reparte los 15 rangos y escribe la placa en el apodo.

Se puede correr las veces que sea, no duplica nada.
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from api import req, load, GUILD  # noqa: E402

DIR = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.path.join(DIR, "estado.json")
BOT = "1585845727974924351"

C = load("channels.json")
R = load("roles.json")

# ─────────── lo que se mide ───────────
TOPS = [
    ("memes-de-frank", "los-mejores-memes", "🏅  LOS MEJORES MEMES",
     "Todavia no hay memes. Sube el tuyo y aparece aca."),
    ("preguntame", "preguntas-mas-votadas", "🔥  LAS PREGUNTAS MAS VOTADAS",
     "Todavia no hay preguntas. Deja la tuya y aparece aca."),
    ("ideas-para-videos", "⭐・ideas-mas-votadas", "⭐  LAS IDEAS MAS VOTADAS",
     "Todavia no hay ideas. Propon la tuya y aparece aca."),
]
CANALES_VOTO = ["memes-de-frank", "tiktoks-de-mis-canciones", "covers-y-versos",
                "hazle-tu-remix", "preguntame", "ideas-para-videos"]
CANALES_CHAT = ["general", "musica", "random"]
TOPE_DIARIO = 30

RANGOS = [
    (0, "01 · Recluta", "RCT"), (25, "02 · Soldado", "SLD"),
    (60, "03 · Cabo", "CBO"), (120, "04 · Sargento", "SGT"),
    (200, "05 · Sargento Mayor", "SGM"), (320, "06 · Subteniente", "STE"),
    (480, "07 · Teniente", "TTE"), (700, "08 · Capitan", "CAP"),
    (1000, "09 · Comandante", "CMD"), (1400, "10 · Coronel", "CNL"),
    (1900, "11 · General", "GRL"), (2600, "12 · Maestro", "MTR"),
    (3500, "13 · Leyenda", "LYD"), (5000, "14 · Legendario", "LGD"),
    (7500, "15 · DIOS", "DIOS"),
]


# ─────────── utilidades ───────────
def estado_leer():
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    return {"users": {}, "vistos": {}, "diario": {"dia": "", "conteo": {}},
            "mes": {"periodo": "", "users": {}}, "salon": []}


def estado_guardar(e):
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ESTADO)


def votos(m):
    """Corazones de verdad: el que pone AutoReacter no cuenta."""
    n = 0
    for r in m.get("reactions", []):
        if r["emoji"]["name"].startswith("❤"):
            n = max(n, r["count"] - 1)
    return n


def corto(m, limite=70):
    t = (m.get("content") or "").replace("\n", " ").strip()
    if not t and m.get("attachments"):
        t = m["attachments"][0]["filename"]
    if not t:
        t = "(sin texto)"
    return t[:limite] + ("…" if len(t) > limite else "")


def medalla(i):
    return ["🥇", "🥈", "🥉"][i] if i < 3 else f"`{i + 1}.`"


def publicar(canal_id, titulo, texto, prefijo=None):
    """Edita el mensaje del bot si ya existe. Si no, lo crea y lo fija.

    `prefijo` sirve para los titulos que cambian solos, como el del mes: busca
    por el principio en vez del titulo entero, asi en enero reescribe el mensaje
    de diciembre en vez de dejarlo tirado.
    """
    marca = prefijo or ("# " + titulo)
    for m in req("GET", f"/channels/{canal_id}/messages?limit=20") or []:
        if m["author"]["id"] == BOT and m["content"].startswith(marca):
            if m["content"] != texto:
                req("PATCH", f"/channels/{canal_id}/messages/{m['id']}", {"content": texto})
            return
    m = req("POST", f"/channels/{canal_id}/messages", {"content": texto})
    try:
        req("PUT", f"/channels/{canal_id}/pins/{m['id']}", None, reason="Top")
    except RuntimeError:
        pass


def ahora():
    return datetime.now(timezone.utc).strftime("%d-%m %H:%M")


# ─────────── 1 · los TOP tipo Reddit ───────────
def actualizar_tops():
    for origen, destino, titulo, vacio in TOPS:
        oid = C[origen]
        msgs = req("GET", f"/channels/{oid}/messages?limit=100") or []
        cands = [m for m in msgs if not m["author"].get("bot") and votos(m) > 0]
        cands.sort(key=lambda m: (-votos(m), m["id"]))
        top = cands[:10]
        L = [f"# {titulo}", ""]
        if not top:
            L.append(vacio)
        else:
            for i, m in enumerate(top):
                L.append(f"{medalla(i)}  **{votos(m)}** ❤️ · <@{m['author']['id']}>")
                L.append(f"> {corto(m)}  ·  [ver](https://discord.com/channels/{GUILD}/{oid}/{m['id']})")
        L += ["", f"-# Se actualiza solo · {ahora()} UTC"]
        publicar(C[destino], titulo, "\n".join(L))


# ─────────── 2 · el LOW SCORE ───────────
def puntos(u):
    return u["v"] * 10 + u["m"]


def nivel_de(p):
    n = 0
    for i, (umbral, _, _) in enumerate(RANGOS):
        if p >= umbral:
            n = i
    return n


def sumar_score(e):
    hoy = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    if e["diario"]["dia"] != hoy:
        e["diario"] = {"dia": hoy, "conteo": {}}

    # corazones recibidos, lo que mas pesa
    for nombre in CANALES_VOTO:
        cid = C[nombre]
        vistos = e["vistos"].get(cid, {})
        nuevos = {}
        for m in req("GET", f"/channels/{cid}/messages?limit=100") or []:
            if m["author"].get("bot"):
                continue
            v = votos(m)
            antes = vistos.get(m["id"], 0)
            if v > antes:
                uid = m["author"]["id"]
                e["users"].setdefault(uid, {"v": 0, "m": 0})["v"] += v - antes
                e["mes"]["users"].setdefault(uid, {"v": 0, "m": 0})["v"] += v - antes
            nuevos[m["id"]] = v
        e["vistos"][cid] = nuevos

    # mensajes, con tope diario para que no se farmee
    for nombre in CANALES_CHAT:
        cid = C[nombre]
        vistos = e["vistos"].get("m" + cid, {})
        nuevos = {}
        for m in req("GET", f"/channels/{cid}/messages?limit=100") or []:
            nuevos[m["id"]] = 1
            if m["author"].get("bot") or m["id"] in vistos:
                continue
            uid = m["author"]["id"]
            if e["diario"]["conteo"].get(uid, 0) >= TOPE_DIARIO:
                continue
            e["diario"]["conteo"][uid] = e["diario"]["conteo"].get(uid, 0) + 1
            e["users"].setdefault(uid, {"v": 0, "m": 0})["m"] += 1
            e["mes"]["users"].setdefault(uid, {"v": 0, "m": 0})["m"] += 1
        e["vistos"]["m" + cid] = nuevos
    return e


def repartir_rangos(e):
    for uid, u in e["users"].items():
        p = puntos(u)
        if p <= 0:
            continue
        nivel = nivel_de(p)
        rol, placa = R[RANGOS[nivel][1]], RANGOS[nivel][2]
        try:
            miembro = req("GET", f"/guilds/{GUILD}/members/{uid}")
        except RuntimeError:
            continue
        if not miembro or "user" in miembro and miembro["user"].get("bot"):
            continue
        tiene = miembro.get("roles", [])
        if rol not in tiene:
            try:
                req("PUT", f"/guilds/{GUILD}/members/{uid}/roles/{rol}", reason="Rango")
                for _, nombre_rol, _ in RANGOS:
                    otro = R[nombre_rol]
                    if otro != rol and otro in tiene:
                        req("DELETE", f"/guilds/{GUILD}/members/{uid}/roles/{otro}", reason="Rango")
            except RuntimeError:
                pass
        # la placa al lado del nombre
        base = (miembro.get("nick") or miembro["user"].get("global_name")
                or miembro["user"]["username"] or "")
        for _, _, pl in RANGOS:
            sufijo = f" [{pl}]"
            if base.endswith(sufijo):
                base = base[: -len(sufijo)]
        apodo = f"{base.strip()} [{placa}]"[:32]
        if miembro.get("nick") != apodo:
            try:
                req("PATCH", f"/guilds/{GUILD}/members/{uid}", {"nick": apodo}, reason="Placa")
            except RuntimeError:
                pass  # al dueno del servidor Discord no deja cambiarle el apodo


def actualizar_circulo(e):
    """EL CIRCULO son los 50 de mas arriba, en vivo.

    No hay corte mensual: si alguien te pasa, sales en la siguiente vuelta.
    """
    lista = sorted(((uid, puntos(u)) for uid, u in e["users"].items() if puntos(u) > 0),
                   key=lambda x: -x[1])
    dentro = {uid for uid, _ in lista[:50]}
    rol = R["El Circulo"]
    miembros = req("GET", f"/guilds/{GUILD}/members?limit=1000") or []
    for m in miembros:
        uid = m["user"]["id"]
        if m["user"].get("bot"):
            continue
        tiene = rol in m.get("roles", [])
        if uid in dentro and not tiene:
            try:
                req("PUT", f"/guilds/{GUILD}/members/{uid}/roles/{rol}", reason="Entra al Circulo")
            except RuntimeError:
                pass
        elif tiene and uid not in dentro:
            try:
                req("DELETE", f"/guilds/{GUILD}/members/{uid}/roles/{rol}", reason="Sale del Circulo")
            except RuntimeError:
                pass
    return len(dentro)


MESES = ["", "ENERO", "FEBRERO", "MARZO", "ABRIL", "MAYO", "JUNIO", "JULIO",
         "AGOSTO", "SEPTIEMBRE", "OCTUBRE", "NOVIEMBRE", "DICIEMBRE"]


def periodo_hoy():
    return datetime.now(timezone.utc).strftime("%Y-%m")


def nombre_mes(periodo):
    a, m = periodo.split("-")
    return f"{MESES[int(m)]} {a}"


def cerrar_mes(e, periodo, campeon_clips):
    """El mes se acaba: el numero 1 queda grabado para siempre en el Salon."""
    if periodo in e.get("salon", []):
        return
    tabla = sorted(((uid, puntos(u)) for uid, u in e["mes"]["users"].items() if puntos(u) > 0),
                   key=lambda x: -x[1])
    L = [f"# 👑  {nombre_mes(periodo)}", ""]
    if tabla:
        L.append(f"🥇  **El numero 1 del mes:** <@{tabla[0][0]}>  ·  {tabla[0][1]} puntos")
        for i, (uid, p) in enumerate(tabla[1:3], start=1):
            L.append(f"{['', '🥈', '🥉'][i]}  <@{uid}>  ·  {p} puntos")
    else:
        L.append("Nadie sumo puntos este mes.")
    if campeon_clips:
        uid, vistas = campeon_clips
        L.append("")
        L.append(f"📡  **El clipper del mes:** <@{uid}>  ·  **{vistas:,}** vistas".replace(",", "."))
    L += ["", "-# Esto no se borra nunca."]
    req("POST", f"/channels/{C['salon-de-la-fama']}/messages", {"content": "\n".join(L)})
    e.setdefault("salon", []).append(periodo)


def filas(tabla, cuantos=15):
    L = []
    for i, (uid, p) in enumerate(tabla[:cuantos]):
        n = nivel_de(p)
        nombre = RANGOS[n][1].split(" · ")[1]
        L.append(f"{medalla(i)}  <@{uid}>  ·  **{p}** pts  ·  {nombre} `[{RANGOS[n][2]}]`")
    return L


def publicar_ranking(e):
    # 1 · el de por vida, que no se borra nunca
    vida = sorted(((uid, puntos(u)) for uid, u in e["users"].items() if puntos(u) > 0),
                  key=lambda x: -x[1])
    L = ["# 🏆  DE POR VIDA", "",
         "Todo lo que has aportado desde que entraste. Esto nunca se reinicia.", ""]
    L += filas(vida) or ["Todavia no hay nadie con puntos. Sube algo y apareces aca."]
    L += ["", "-# Tu rango sale de esta tabla y no se pierde nunca.",
          f"-# Se actualiza solo · {ahora()} UTC"]
    publicar(C["ranking-general"], "🏆  DE POR VIDA", "\n".join(L))

    # 2 · el del mes, que empieza de cero el dia 1
    mes = sorted(((uid, puntos(u)) for uid, u in e["mes"]["users"].items() if puntos(u) > 0),
                 key=lambda x: -x[1])
    L = [f"# 📈  {nombre_mes(e['mes']['periodo'] or periodo_hoy())}", "",
         "La carrera del mes. El dia 1 vuelve a cero y empieza de nuevo.", ""]
    L += filas(mes) or ["Este mes todavia no suma nadie. El primero que suba algo abre la tabla."]
    L += ["", f"-# Un ❤️ recibido vale 10 puntos. Un mensaje vale 1, con tope de {TOPE_DIARIO} al dia.",
          "-# El numero 1 al cerrar el mes queda para siempre en el salon de la fama.",
          f"-# Se actualiza solo · {ahora()} UTC"]
    publicar(C["ranking-general"], "", "\n".join(L), prefijo="# 📈  ")


def main():
    inicio = time.time()
    actualizar_tops()
    e = estado_leer()

    import clippers
    # Si cambio el mes, primero se graba el campeon y despues se borra la pizarra.
    hoy = periodo_hoy()
    viejo = e["mes"].get("periodo") or ""
    if viejo and viejo != hoy:
        cerrar_mes(e, viejo, clippers.campeon_del_mes(viejo))
        e["mes"] = {"periodo": hoy, "users": {}}
    elif not viejo:
        e["mes"]["periodo"] = hoy

    e = sumar_score(e)
    estado_guardar(e)
    repartir_rangos(e)
    en_circulo = actualizar_circulo(e)
    publicar_ranking(e)
    estado_guardar(e)
    con_puntos = sum(1 for u in e["users"].values() if puntos(u) > 0)

    try:
        cuantos, vistas = clippers.vuelta()
    except Exception as err:  # LOW ARMY no puede tumbar el resto del motor
        cuantos, vistas = -1, 0
        print(f"  LOW ARMY fallo: {err}")

    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] "
          f"vuelta lista en {time.time() - inicio:.1f}s · {con_puntos} con puntos · "
          f"{en_circulo} en el circulo · {cuantos} clippers con {vistas:,} vistas".replace(",", "."))


if __name__ == "__main__":
    main()

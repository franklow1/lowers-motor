# -*- coding: utf-8 -*-
"""LOWERS · LOW ARMY: registro de cuentas, conteo de vistas y tabla de clippers.

Como cuenta las vistas, sin pagar nada:
  · TikTok y YouTube se leen directo de la pagina publica.
  · Instagram y X no se dejan leer, asi que ahi vale el numero que escribe
    el clipper y que el revisor aprueba con el ✅.

La vista que vale es la del dia 7. Si el clip se borra, se resta.
"""
import json
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

from api import req, load, GUILD

DIR = os.path.dirname(os.path.abspath(__file__))
ESTADO = os.path.join(DIR, "clippers.json")
BOT = "1585845727974924351"
NAVEGADOR = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
             "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

C = load("channels.json")
R = load("roles.json")

METAS = [(10_000, "Clipper Verificado"), (100_000, "Clipper Avanzado"),
         (500_000, "Clipper Profesional"), (1_000_000, "Clipper Partner")]
ROLES_CLIPPER = ["Clipper", "Clipper Verificado", "Clipper Avanzado",
                 "Clipper Profesional", "Clipper Partner"]
DIAS_CONTEO = 7
DIAS_VIGILANCIA = 30
REVISORES = ["Revisor", "Admin", "Mod"]


# ─────────── estado ───────────
def leer():
    if os.path.exists(ESTADO):
        with open(ESTADO, encoding="utf-8") as f:
            return json.load(f)
    return {"cuentas": {}, "clips": {}, "avisados": []}


def guardar(e):
    tmp = ESTADO + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(e, f, ensure_ascii=False, indent=1)
    os.replace(tmp, ESTADO)


def cuando(msg):
    return datetime.fromisoformat(msg["timestamp"].replace("Z", "+00:00"))


def reaccionar(cid, mid, emoji):
    try:
        req("PUT", f"/channels/{cid}/messages/{mid}/reactions/{emoji}/@me")
    except RuntimeError:
        pass


# ─────────── leer vistas ───────────
def bajar(url):
    pedido = urllib.request.Request(url, headers={
        "User-Agent": NAVEGADOR, "Accept-Language": "es-ES,es;q=0.9"})
    with urllib.request.urlopen(pedido, timeout=25) as r:
        return r.read().decode("utf-8", "ignore")


def vistas_de(url):
    """Devuelve (vistas, existe). vistas None = no se pudo leer."""
    try:
        html = bajar(url)
    except urllib.error.HTTPError as err:
        if err.code in (404, 410):
            return None, False
        return None, True
    except Exception:
        return None, True

    if "tiktok.com" in url:
        m = re.search(r'"playCount":(\d+)', html)
        # Si la pagina carga pero no trae el contador, el video ya no esta.
        return (int(m.group(1)), True) if m else (None, False)
    if "youtube.com" in url or "youtu.be" in url:
        m = re.search(r'"viewCount":"(\d+)"', html)
        return (int(m.group(1)), True) if m else (None, False)
    return None, True   # Instagram y X no se dejan leer


def vistas_escritas(texto):
    """Para Instagram y X: el numero que escribio el clipper.

    Con sufijo k o M, el punto y la coma son decimales (1.2M = 1.200.000).
    Sin sufijo, son separador de miles (12.500 = 12500).
    """
    m = re.search(r"(?:vistas|views)\s*[:\-]?\s*([\d.,]+)\s*([km])?", texto, re.I)
    if not m:
        return None
    crudo, sufijo = m.group(1).strip(".,"), m.group(2)
    if sufijo:
        n = float(crudo.replace(",", "."))
        n *= 1_000 if sufijo.lower() == "k" else 1_000_000
    else:
        n = float(re.sub(r"[.,]", "", crudo))
    return int(n)


# ─────────── 1 · registro de cuentas ───────────
PLATAFORMAS = {"tiktok": "TikTok", "instagram": "Instagram", "ig": "Instagram",
               "youtube": "YouTube", "yt": "YouTube", "x": "X", "twitter": "X"}


def suplanta(handle):
    limpio = re.sub(r"[^a-z0-9]", "", handle.lower())
    return limpio in ("franklow", "frankl0w", "franklowoficial", "franklowofficial")


def revisar_registros(e):
    cid = C["registra-tu-cuenta"]
    for m in req("GET", f"/channels/{cid}/messages?limit=50") or []:
        if m["author"].get("bot") or m["id"] in e["cuentas"].get("_vistos", []):
            continue
        texto = m.get("content", "")
        plataforma = next((v for k, v in PLATAFORMAS.items()
                           if re.search(rf"\b{k}\b", texto, re.I)), None)
        handle = re.search(r"@([A-Za-z0-9_.]{2,30})", texto)
        e["cuentas"].setdefault("_vistos", []).append(m["id"])
        if not plataforma or not handle:
            reaccionar(cid, m["id"], "%E2%9D%93")      # ❓ falta algo
            continue
        if suplanta(handle.group(1)):
            reaccionar(cid, m["id"], "%E2%9D%8C")      # ❌ se hace pasar por Frank
            continue
        lista = e["cuentas"].setdefault(m["author"]["id"], [])
        if not any(c["handle"].lower() == handle.group(1).lower() for c in lista):
            lista.append({"plataforma": plataforma, "handle": handle.group(1)})
        reaccionar(cid, m["id"], "%E2%9C%85")          # ✅ registrada
        try:
            req("PUT", f"/guilds/{GUILD}/members/{m['author']['id']}/roles/{R['Clipper']}",
                reason="Cuenta registrada")
        except RuntimeError:
            pass
    e["cuentas"]["_vistos"] = e["cuentas"].get("_vistos", [])[-400:]
    return e


# ─────────── 2 · entrega de clips ───────────
def aprobado_por_revisor(cid, mid, autor):
    """Mira si alguien del staff puso el ✅."""
    try:
        usuarios = req("GET", f"/channels/{cid}/messages/{mid}/reactions/%E2%9C%85?limit=20") or []
    except RuntimeError:
        return False
    roles_staff = {R[n] for n in REVISORES}
    for u in usuarios:
        if u["id"] in (autor, BOT):
            continue
        try:
            miembro = req("GET", f"/guilds/{GUILD}/members/{u['id']}")
        except RuntimeError:
            continue
        if roles_staff & set(miembro.get("roles", [])):
            return True
    return False


def revisar_clips(e):
    cid = C["entrega-de-clips"]
    ahora = datetime.now(timezone.utc)
    for m in req("GET", f"/channels/{cid}/messages?limit=100") or []:
        if m["author"].get("bot"):
            continue
        url = re.search(r"https?://\S+", m.get("content", ""))
        if not url:
            continue
        clip = e["clips"].get(m["id"])
        if clip is None:
            clip = {"user": m["author"]["id"], "url": url.group(0).rstrip(").,"),
                    "t": m["timestamp"], "aprobado": False, "vistas": 0,
                    "contado": False, "borrado": False,
                    "escritas": vistas_escritas(m.get("content", ""))}
            e["clips"][m["id"]] = clip
            reaccionar(cid, m["id"], "%F0%9F%91%80")   # 👀 en seguimiento
        if not clip["aprobado"]:
            clip["aprobado"] = aprobado_por_revisor(cid, m["id"], clip["user"])
            if not clip["aprobado"]:
                continue

        edad = ahora - cuando(m)
        if not clip["contado"] and edad >= timedelta(days=DIAS_CONTEO):
            v, existe = vistas_de(clip["url"])
            if v is None:
                v = clip.get("escritas") or 0
            if existe:
                clip["vistas"] = v
                clip["contado"] = True
                clip["periodo"] = ahora_periodo()
        elif clip["contado"] and not clip["borrado"] and edad <= timedelta(days=DIAS_VIGILANCIA):
            _, existe = vistas_de(clip["url"])
            # Dos fallos seguidos para no restar por una caida pasajera de la red.
            clip["fallos"] = 0 if existe else clip.get("fallos", 0) + 1
            if clip["fallos"] >= 2:
                clip["borrado"] = True       # las vistas se le restan solas al sumar
                reaccionar(cid, m["id"], "%F0%9F%97%91%EF%B8%8F")   # 🗑️
    return e


# ─────────── 3 · la tabla y los rangos ───────────
def ahora_periodo():
    return datetime.now(timezone.utc).strftime("%Y-%m")


def totales(e, periodo=None):
    """Sin periodo, las vistas de por vida. Con periodo, solo las de ese mes."""
    t = {}
    for clip in e["clips"].values():
        if not clip["contado"] or clip["borrado"]:
            continue
        if periodo and clip.get("periodo") != periodo:
            continue
        t[clip["user"]] = t.get(clip["user"], 0) + clip["vistas"]
    return t


def campeon_del_mes(periodo):
    """El clipper numero 1 de un mes, para el salon de la fama."""
    t = totales(leer(), periodo)
    if not t:
        return None
    uid = max(t, key=t.get)
    return uid, t[uid]


def rango_de(vistas):
    nombre = "Clipper"
    for meta, rol in METAS:
        if vistas >= meta:
            nombre = rol
    return nombre


def repartir_roles(e, t):
    for uid, vistas in t.items():
        objetivo = R[rango_de(vistas)]
        try:
            miembro = req("GET", f"/guilds/{GUILD}/members/{uid}")
        except RuntimeError:
            continue
        tiene = miembro.get("roles", [])
        if objetivo in tiene:
            continue
        try:
            req("PUT", f"/guilds/{GUILD}/members/{uid}/roles/{objetivo}", reason="Meta de vistas")
        except RuntimeError:
            continue
        for nombre in ROLES_CLIPPER:
            otro = R[nombre]
            if otro != objetivo and otro != R["Clipper"] and otro in tiene:
                try:
                    req("DELETE", f"/guilds/{GUILD}/members/{uid}/roles/{otro}", reason="Meta de vistas")
                except RuntimeError:
                    pass
        aviso = f"ascenso:{uid}:{rango_de(vistas)}"
        if aviso not in e["avisados"]:
            e["avisados"].append(aviso)
            req("POST", f"/channels/{C['anuncios']}/messages", {"content":
                f"📡 <@{uid}> acaba de llegar a **{rango_de(vistas)}** con "
                f"**{vistas:,}** vistas verificadas.".replace(",", ".")})


def publicar_tabla(e, t):
    from motor import medalla, publicar, ahora as hora, nombre_mes
    pendientes = sum(1 for c in e["clips"].values() if c["aprobado"] and not c["contado"])

    def filas(tabla, vacio):
        lista = sorted(tabla.items(), key=lambda x: -x[1])
        if not lista:
            return [vacio]
        return [f"{medalla(i)}  <@{uid}>  ·  **{v:,}**".replace(",", ".") +
                f" vistas  ·  {rango_de(v)}" for i, (uid, v) in enumerate(lista[:20])]

    # 1 · de por vida, que es lo que define el rango
    L = ["# 🏆  VISTAS DE POR VIDA", "",
         "Todo lo que has generado desde que entraste. Esto nunca se reinicia, "
         "y es lo que decide tu rango.", ""]
    L += filas(t, "Todavia no hay vistas contadas. El primer clip abre la tabla.")
    L += ["", f"-# Vistas verificadas al dia {DIAS_CONTEO}. {pendientes} clip(s) todavia contando.",
          f"-# Se actualiza solo · {hora()} UTC"]
    publicar(C["tabla-de-clippers"], "🏆  VISTAS DE POR VIDA", "\n".join(L))

    # 2 · el mes, que empieza de cero el dia 1
    periodo = ahora_periodo()
    L = [f"# 📈  {nombre_mes(periodo)}", "",
         "La carrera del mes. El dia 1 vuelve a cero.", ""]
    L += filas(totales(e, periodo), "Este mes todavia no cuenta nadie.")
    L += ["", "-# El numero 1 al cerrar el mes queda para siempre en el salon de la fama.",
          f"-# Se actualiza solo · {hora()} UTC"]
    publicar(C["tabla-de-clippers"], "", "\n".join(L), prefijo="# 📈  ")


def vuelta():
    e = leer()
    e = revisar_registros(e)
    e = revisar_clips(e)
    t = totales(e)
    repartir_roles(e, t)
    publicar_tabla(e, t)
    guardar(e)
    return len(t), sum(t.values())

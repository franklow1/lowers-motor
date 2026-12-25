# -*- coding: utf-8 -*-
from api import req, bits, load, save, GUILD
R, C = load("roles.json"), load("channels.json")
EVERYONE = GUILD
READ  = bits("VIEW_CHANNEL","READ_MESSAGE_HISTORY")
TALK  = bits("SEND_MESSAGES","ADD_REACTIONS","EMBED_LINKS","ATTACH_FILES","USE_EXTERNAL_EMOJIS")
SEND  = bits("SEND_MESSAGES")
REACT = bits("ADD_REACTIONS")
THREAD = bits("CREATE_PUBLIC_THREADS","SEND_MESSAGES_IN_THREADS")
REQUEST_TO_SPEAK = 1 << 32
def ow(rid, allow=0, deny=0):
    return {"id": rid, "type": 0, "allow": str(allow), "deny": str(deny)}

# 1) Nueva categoria EL SHOW, justo despues de EL ESTUDIO
cat = req("POST", f"/guilds/{GUILD}/channels", {"name": "🎬・EL SHOW", "type": 4}, reason="EL SHOW")
C["🎬・EL SHOW"] = cat["id"]
print("categoria EL SHOW:", cat["id"])

# 2) Canales nuevos de EL SHOW
nuevos = [
 ("⭐・ideas-mas-votadas", 0, "Automatico. Las ideas que pasaron los votos. Lo de mas arriba es lo que hago.",
  [ow(EVERYONE, allow=REACT, deny=SEND | THREAD)]),
 ("🎭 El Escenario", 13, "El escenario del directo. Aca se sube la gente, de a uno, cuando le toca.",
  [ow(EVERYONE, allow=bits("VIEW_CHANNEL","CONNECT") | REQUEST_TO_SPEAK)]),
 ("🪑 Sala de espera", 2, None, []),
]
for name, kind, topic, cow in nuevos:
    body = {"name": name, "type": kind, "parent_id": cat["id"], "permission_overwrites": cow}
    if topic:
        body["topic"] = topic
    c = req("POST", f"/guilds/{GUILD}/channels", body, reason="EL SHOW")
    C[name] = c["id"]
    print("  ", c["id"], name)

# 3) Mover los dos canales de votos a EL SHOW
for n in ["los-mejores-memes", "preguntas-mas-votadas"]:
    req("PATCH", f"/channels/{C[n]}", {"parent_id": cat["id"]}, reason="EL SHOW")
    print("movido:", n)

# 4) Nombres con emoji, para que se vea pro
RENAME = {
 "bienvenida": "👋・bienvenida", "anuncios": "📢・anuncios", "elige-tus-roles": "🔔・elige-tus-roles",
 "general": "💬・general", "musica": "🎧・musica", "random": "🎲・random",
 "Mi Casa": "🏠 Mi Casa", "Crear sala": "➕ Crear sala",
 "memes-de-frank": "😂・memes-de-frank", "tiktoks-de-mis-canciones": "📱・tiktoks-de-mis-canciones",
 "covers-y-versos": "🎤・covers-y-versos", "hazle-tu-remix": "🎚️・hazle-tu-remix",
 "preguntame": "❓・preguntas-a-frank", "ideas-para-videos": "💡・ideas-para-videos",
 "los-mejores-memes": "🏅・los-mejores-memes", "preguntas-mas-votadas": "🔥・preguntas-mas-votadas",
 "empieza-aqui": "🚀・empieza-aqui", "materia-prima": "📦・materia-prima",
 "registra-tu-cuenta": "🪪・registra-tu-cuenta", "entrega-de-clips": "📤・entrega-de-clips",
 "tabla-de-clippers": "📊・tabla-de-clippers", "zona-partners": "💰・zona-partners",
 "ranking-general": "📈・ranking-general", "salon-de-la-fama": "👑・salon-de-la-fama",
 "circulo": "✨・circulo", "primicias": "🎁・primicias",
 "staff": "🛠️・staff", "registro": "📋・registro", "tickets": "🎫・tickets",
 "cola-de-moderacion": "⚖️・cola-de-moderacion",
}
for old, new in RENAME.items():
    req("PATCH", f"/channels/{C[old]}", {"name": new}, reason="Acabado visual")
print("renombrados:", len(RENAME))

# 5) Orden de categorias con EL SHOW adentro
order = ["📌・ENTRADA","🐺・LOWERS","🎙️・EL ESTUDIO","🎬・EL SHOW","📡・LOW ARMY",
         "🏆・RANKINGS","🔒・EL CIRCULO","🛠️・STAFF"]
req("PATCH", f"/guilds/{GUILD}/channels",
    [{"id": C[n], "position": i} for i, n in enumerate(order)], reason="Orden")
save("channels.json", C)
print("orden aplicado")

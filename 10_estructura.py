# -*- coding: utf-8 -*-
from api import req, bits, load, save, GUILD
R, C = load("roles.json"), load("channels.json")
EVERYONE = GUILD
READ, REACT = bits("VIEW_CHANNEL","READ_MESSAGE_HISTORY"), bits("ADD_REACTIONS")
TALK = bits("SEND_MESSAGES","ADD_REACTIONS","EMBED_LINKS","ATTACH_FILES","USE_EXTERNAL_EMOJIS")
SEND, THREAD = bits("SEND_MESSAGES"), bits("CREATE_PUBLIC_THREADS","SEND_MESSAGES_IN_THREADS")

# 1) Nombre en tercera persona
req("PATCH", f"/channels/{C['tiktoks-de-mis-canciones']}",
    {"name": "📱・tiktoks-con-sus-canciones"}, reason="Tercera persona")

# 2) Canal de fila sin limite, dentro de EL SHOW
fila = req("POST", f"/guilds/{GUILD}/channels", {
    "name": "🙋・pide-tu-turno", "type": 0, "parent_id": C["🎬・EL SHOW"],
    "topic": "Escribe aca para pedir tu turno en el escenario. La fila no tiene limite.",
    "rate_limit_per_user": 30}, reason="Fila del live")
C["🙋・pide-tu-turno"] = fila["id"]
print("creado:", fila["name"])

# 3) Sala de espera al maximo
req("PATCH", f"/channels/{C['🪑 Sala de espera']}", {"user_limit": 99}, reason="Fila mas larga")

# 4) Que el escenario se vea y se escuche sin pedir nada
req("PATCH", f"/channels/{C['🎭 El Escenario']}", {"permission_overwrites": [
    {"id": EVERYONE, "type": 0,
     "allow": str(bits("VIEW_CHANNEL","CONNECT","READ_MESSAGE_HISTORY","USE_VAD") | (1 << 32)),
     "deny": str(bits("SPEAK"))},
    {"id": R["Admin"], "type": 0, "allow": str(bits("VIEW_CHANNEL","CONNECT","SPEAK","MUTE_MEMBERS","MOVE_MEMBERS","MANAGE_CHANNELS"))},
    {"id": R["Mod"], "type": 0, "allow": str(bits("VIEW_CHANNEL","CONNECT","SPEAK","MUTE_MEMBERS","MOVE_MEMBERS","MANAGE_CHANNELS"))},
]}, reason="Escenario abierto a todos")

# 5) Orden final de EL SHOW
req("PATCH", f"/guilds/{GUILD}/channels", [
    {"id": C["los-mejores-memes"], "position": 0},
    {"id": C["preguntas-mas-votadas"], "position": 1},
    {"id": C["⭐・ideas-mas-votadas"], "position": 2},
    {"id": C["🙋・pide-tu-turno"], "position": 3},
    {"id": C["🎭 El Escenario"], "position": 4},
    {"id": C["🪑 Sala de espera"], "position": 5},
], reason="Orden")

# 6) Descripciones que quedan SIEMPRE visibles arriba de cada canal
TOPICS = {
 "bienvenida": "Lee las reglas y aceptalas. Es la unica puerta del servidor.",
 "anuncios": "Lanzamientos, lives y ganadores. Aca escribe solo Frank.",
 "elige-tus-roles": "Marca que avisos quieres recibir. Si no marcas nada, no te llega nada.",
 "general": "El chat de todos. Aca se habla de lo que sea.",
 "musica": "Que estas escuchando. Canciones de Frank y de quien sea.",
 "random": "Lo que no calza en ningun otro lado. Aca va todo lo demas.",
 "memes-de-frank": "Memes de Frank. Uno por mensaje. Vota con ❤️. Los mas votados salen en el video.",
 "tiktoks-de-mis-canciones": "Tu TikTok usando una cancion de Frank. Pega el link. El los califica del 1 al 10 en el live.",
 "covers-y-versos": "Cantala, rapeala o tocala. Lo mejor entra al video.",
 "hazle-tu-remix": "Tu version de una cancion de Frank. Si le gusta una, la sacan juntos.",
 "preguntame": "Una pregunta por mensaje. Vota con ❤️. Las mas votadas las responde en el live.",
 "ideas-para-videos": "Una idea por mensaje. Vota con ❤️. Lo mas votado lo hace.",
 "los-mejores-memes": "Automatico. Los memes mas votados. De aca salen los del video.",
 "preguntas-mas-votadas": "Automatico. Las preguntas mas votadas. Estas son las que responde.",
 "⭐・ideas-mas-votadas": "Automatico. Las ideas mas votadas. Esto es lo que viene.",
 "🎭 El Escenario": "El escenario del live. Aca sube la gente, de a uno, cuando le toca.",
 "empieza-aqui": "Las reglas de LOW ARMY y las cinco metas. Acepta para entrar.",
 "materia-prima": "Material para clipear: raws, canciones, acapellas, portadas. Solo lectura.",
 "registra-tu-cuenta": "Registra tu cuenta antes de subir. Sin registrar, tus vistas no cuentan.",
 "entrega-de-clips": "Pega el link del clip dentro de los 30 minutos de publicado, con captura de las vistas.",
 "tabla-de-clippers": "La tabla de vistas de todos los clippers. Se actualiza sola.",
 "zona-partners": "Desde 1.000.000 de vistas verificadas. Campanas pagas y canal directo con Frank.",
 "ranking-general": "El LOW SCORE de todos y los 15 rangos. Aca se ve quien aporta mas.",
 "salon-de-la-fama": "Los primeros de cada mes. Esto no se borra nunca.",
 "circulo": "Los 50 con mas LOW SCORE del mes. Se entra y se sale el dia 1.",
 "primicias": "Lo que todavia no sale. Si sale de aca, se pierde el acceso.",
}
for k, t in TOPICS.items():
    req("PATCH", f"/channels/{C[k]}", {"topic": t}, reason="Descripcion visible")
print("descripciones puestas:", len(TOPICS))
save("channels.json", C)

# -*- coding: utf-8 -*-
from api import req, load, bits, GUILD
R, C = load("roles.json"), load("channels.json")

# Quitar creacion de hilos al @everyone para que los canales arranquen limpios
cur = 2222085186637377
new = cur & ~bits("CREATE_PUBLIC_THREADS")
req("PATCH", f"/guilds/{GUILD}/roles/{GUILD}", {"permissions": str(new)}, reason="Base de @everyone")
print("@everyone ajustado")

default_channels = [C[n] for n in ["bienvenida","anuncios","elige-tus-roles","general","musica",
    "random","memes-de-frank","tiktoks-de-mis-canciones","covers-y-versos","hazle-tu-remix",
    "preguntame","ideas-para-videos","empieza-aqui","ranking-general"]]

prompts = [
 {"id": "0", "type": 0, "single_select": False, "required": False, "in_onboarding": True,
  "title": "Que avisos quieres recibir",
  "options": [
    {"id": "0", "title": "Lanzamientos", "description": "Cancion nueva, y aviso cuando prendo el live",
     "role_ids": [R["Lanzamientos"]], "channel_ids": [], "emoji": {"name": "\U0001F514"}},
    {"id": "1", "title": "Mision", "description": "Cuando hay material nuevo para clipear",
     "role_ids": [R["Mision"]], "channel_ids": [], "emoji": {"name": "\U0001F3AC"}},
    {"id": "2", "title": "Sorteos", "description": "Cuando regalo algo",
     "role_ids": [R["Sorteos"]], "channel_ids": [], "emoji": {"name": "\U0001F381"}},
  ]},
 {"id": "1", "type": 0, "single_select": False, "required": False, "in_onboarding": True,
  "title": "A que vienes",
  "options": [
    {"id": "0", "title": "A subir memes", "description": "Los mas votados los reacciono en el live",
     "role_ids": [], "channel_ids": [C["memes-de-frank"]], "emoji": {"name": "\U0001F602"}},
    {"id": "1", "title": "A la musica", "description": "Covers, remixes y TikToks con mis canciones",
     "role_ids": [], "channel_ids": [C["covers-y-versos"], C["hazle-tu-remix"], C["tiktoks-de-mis-canciones"]], "emoji": {"name": "\U0001F3A4"}},
    {"id": "2", "title": "A hacer clips", "description": "LOW ARMY: se demuestra primero y se cobra despues",
     "role_ids": [], "channel_ids": [C["empieza-aqui"]], "emoji": {"name": "\U0001F4E1"}},
    {"id": "3", "title": "A hablar con la gente", "description": "El chat y las salas de voz",
     "role_ids": [], "channel_ids": [C["general"], C["musica"]], "emoji": {"name": "\U0001F43A"}},
  ]},
]

try:
    req("PUT", f"/guilds/{GUILD}/onboarding",
        {"prompts": prompts, "default_channel_ids": default_channels, "enabled": True, "mode": 0},
        reason="Onboarding LOWERS")
    print("onboarding activado")
except RuntimeError as e:
    print("onboarding NO:", str(e)[:400])

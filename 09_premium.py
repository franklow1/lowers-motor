# -*- coding: utf-8 -*-
from api import req, load, GUILD
C = load("channels.json")
def ch(n): return f"<#{C[n]}>"

# 1) Descripcion del servidor, que es lo que se ve en el perfil y en la invitacion
req("PATCH", f"/guilds/{GUILD}", {
    "description": "El Discord de Frank Low. Aca se eligen los memes, las preguntas y las canciones que salen en los videos. Y aca se entera primero."
}, reason="Acabado")
print("descripcion lista")

# 2) Pantalla de bienvenida, la que se ve ANTES de entrar
try:
    req("PATCH", f"/guilds/{GUILD}/welcome-screen", {
      "enabled": True,
      "description": "Aca se decide lo que hago. Sube, vota y sal en el video.",
      "welcome_channels": [
        {"channel_id": C["bienvenida"], "description": "Empieza aca", "emoji_name": "\U0001F44B"},
        {"channel_id": C["memes-de-frank"], "description": "Sube tus memes", "emoji_name": "\U0001F602"},
        {"channel_id": C["covers-y-versos"], "description": "Canta mis canciones", "emoji_name": "\U0001F3A4"},
        {"channel_id": C["empieza-aqui"], "description": "Hazme clips y cobra", "emoji_name": "\U0001F4E1"},
        {"channel_id": C["ranking-general"], "description": "Sube de rango", "emoji_name": "\U0001F3C6"},
      ]}, reason="Acabado")
    print("pantalla de bienvenida lista")
except RuntimeError as e:
    print("pantalla NO:", str(e)[:200])

# 3) Fijados de los canales nuevos
def post(channel, content, pin=True):
    m = req("POST", f"/channels/{C[channel]}/messages", {"content": content})
    if pin:
        req("PUT", f"/channels/{C[channel]}/pins/{m['id']}", None, reason="Fijado")

post("⭐・ideas-mas-votadas", f"""Automatico. Las ideas de {ch('ideas-para-videos')} que pasaron los votos caen aca solas.

Lo que esta mas arriba es lo que hago.""")

post("🎭 El Escenario", f"""Aca se sube la gente en el directo, de a uno.

**Como funciona**
1 · Entra a {ch('🪑 Sala de espera')} y pide tu turno.
2 · Cuando te toca, te subo al escenario.
3 · Tienes 60 segundos. Despues baja el siguiente.

Mientras esperas puedes escuchar todo. El microfono se abre solo cuando te toca.""")

# 4) Rehacer el mapa de bienvenida con EL SHOW adentro
msgs = req("GET", f"/channels/{C['bienvenida']}/messages?limit=10")
mapa = [m for m in msgs if m["content"].startswith("## EL MAPA")]
nuevo = f"""## EL MAPA

**🐺 LOWERS** · el chat. {ch('general')} para lo que sea, {ch('musica')} para hablar de canciones, {ch('random')} para todo lo demas. Y dos salas de voz: 🏠 Mi Casa siempre abierta, y ➕ Crear sala para armarte la tuya.

**🎙️ EL ESTUDIO** · aca subes tu.
{ch('memes-de-frank')} · tus memes mios
{ch('tiktoks-de-mis-canciones')} · tu TikTok con mi cancion
{ch('covers-y-versos')} · cantala, rapeala o tocala
{ch('hazle-tu-remix')} · haz tu version
{ch('preguntame')} · lo que me quieras preguntar
{ch('ideas-para-videos')} · el video que quieres que haga

**🎬 EL SHOW** · lo que la comunidad voto y llega al video.
{ch('los-mejores-memes')} · {ch('preguntas-mas-votadas')} · {ch('⭐・ideas-mas-votadas')}
Y el 🎭 Escenario, donde se sube la gente en los directos.

**📡 LOW ARMY** · los que hacen clips mios y van camino a cobrar por hacerlo. Empieza en {ch('empieza-aqui')}.

**🏆 RANKINGS** · tu LOW SCORE y los 15 rangos, en {ch('ranking-general')}.

**🔒 EL CIRCULO** · los 50 que mas aportan cada mes. Se entra y se sale.

Pasa por {ch('elige-tus-roles')} y marca que avisos quieres."""
if mapa:
    req("PATCH", f"/channels/{C['bienvenida']}/messages/{mapa[0]['id']}", {"content": nuevo})
    print("mapa actualizado")
else:
    post("bienvenida", nuevo)
    print("mapa republicado")

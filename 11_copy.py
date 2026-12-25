# -*- coding: utf-8 -*-
from api import req, load, GUILD
C = load("channels.json")
def ch(n): return f"<#{C[n]}>"

DESTINOS = ["bienvenida","elige-tus-roles","memes-de-frank","tiktoks-de-mis-canciones",
 "covers-y-versos","hazle-tu-remix","preguntame","ideas-para-videos","empieza-aqui",
 "registra-tu-cuenta","entrega-de-clips","materia-prima","ranking-general","circulo",
 "primicias","staff","los-mejores-memes","preguntas-mas-votadas","⭐・ideas-mas-votadas",
 "🙋・pide-tu-turno","tabla-de-clippers","salon-de-la-fama","zona-partners"]
for t in DESTINOS:
    for m in req("GET", f"/channels/{C[t]}/messages?limit=50") or []:
        req("DELETE", f"/channels/{C[t]}/messages/{m['id']}", reason="Reescritura")

def post(canal, texto, fijar=True):
    m = req("POST", f"/channels/{C[canal]}/messages", {"content": texto})
    if fijar:
        try:
            req("PUT", f"/channels/{C[canal]}/pins/{m['id']}", None, reason="Instrucciones")
        except RuntimeError:
            pass
    return m["id"]

# ═══════════ BIENVENIDA
post("bienvenida", """# 🐺  LOWERS

Este es el Discord de **Frank Low**.

No es un grupo de fans. Es donde se decide lo que sale en los videos.

Los memes que reacciona salen de aca. Las preguntas que responde salen de aca. Las ideas que graba las eligen ustedes. Y lo que todavia no sale, se escucha aca primero.

**Tres cosas y ya**
> **1.** Aca se entera primero.
> **2.** El que sube, aparece. El que mira, mira.
> **3.** Mientras mas aportas, mas rango tienes.

**📱 Bajate la app**
> Discord anda mucho mejor en la app que en el navegador, y es gratis.
> Buscala como **Discord** en la App Store o en Google Play.
> Con la app te llega el aviso cuando Frank prende el live.""")

post("bienvenida", """## 📜  LAS REGLAS

**1 · Respeto, siempre**
> Aca no se humilla a nadie. Nada de racismo, homofobia, ni burlas al fisico de nadie.
> Se puede discutir. No se puede faltar el respeto.

**2 · Nada de spam**
> Ni links raros, ni promocion de tu canal, ni publicidad por privado.

**3 · Cada cosa en su canal**
> Los memes en el de memes, las preguntas en el de preguntas. Asi no se pierde nada.

**4 · Lo de adentro se queda adentro**
> Lo que se escucha antes de tiempo no sale del servidor.

**5 · Frank nunca escribe primero por privado**
> Si alguien con su nombre te escribe pidiendo algo, es una estafa. Reportalo a un mod.

**6 · Lo que subes, el lo puede usar**
> Los memes, covers, clips y TikToks que subas aca los puede mostrar en sus videos y redes, con tu nombre.

**Si rompes una**
> Aviso. Silencio de una hora. Silencio de un dia. Y afuera.
> Las faltas de respeto graves son expulsion directa, sin aviso previo.""")

post("bienvenida", f"""## 🗺️  DONDE ESTA CADA COSA

**🐺 LOWERS · el chat**
> {ch('general')} para lo que sea · {ch('musica')} para hablar de canciones · {ch('random')} para el resto
> 🏠 Mi Casa esta siempre abierta, y en ➕ Crear sala te armas la tuya.

**🎙️ EL ESTUDIO · aca subes tu**
> {ch('memes-de-frank')} · tus memes de Frank
> {ch('tiktoks-de-mis-canciones')} · tu TikTok con una cancion suya
> {ch('covers-y-versos')} · cantala, rapeala o tocala
> {ch('hazle-tu-remix')} · tu version de un tema suyo
> {ch('preguntame')} · lo que le quieras preguntar
> {ch('ideas-para-videos')} · el video que quieres que haga

**🎬 EL SHOW · lo que gano la votacion**
> {ch('los-mejores-memes')} · {ch('preguntas-mas-votadas')} · {ch('⭐・ideas-mas-votadas')}
> Y el 🎭 Escenario, donde sube la gente en los lives. Pide turno en {ch('🙋・pide-tu-turno')}.

**📡 LOW ARMY · los clippers**
> Los que hacen clips de Frank y van camino a cobrar por eso. Entra por {ch('empieza-aqui')}.

**🏆 RANKINGS**
> Tu LOW SCORE y los 15 rangos, en {ch('ranking-general')}.

**🔒 EL CIRCULO**
> Los 50 que mas aportan cada mes. Se entra y se sale.

Antes de nada, pasa por {ch('elige-tus-roles')}.""")

# ═══════════ AVISOS
post("elige-tus-roles", """## 🔔  ELIGE TUS AVISOS

Marca solo lo que quieras que te llegue. El que no marca nada no recibe nada, y eso tambien esta bien.

> 🔔  **Lanzamientos** · cancion nueva y aviso cuando Frank prende el live
> 🎬  **Mision** · cuando hay material nuevo para clipear
> 🎁  **Sorteos** · cuando regala algo

**Como se marca**
> Toca el emoji aca abajo. Para sacartelo, tocalo de nuevo.""")

# ═══════════ EL ESTUDIO
post("memes-de-frank", f"""## 😂  MEMES DE FRANK

**Que se sube**
> Memes de Frank. Uno por mensaje, asi se votan mejor.

**Como se vota**
> Un toque en el ❤️ del mensaje. Eso es todo.

**Que pasa con el tuyo**
> Si junta suficientes ❤️, sube solo a {ch('los-mejores-memes')}.
> De ahi salen los que Frank reacciona en el video de la semana.

Al final de cada live el pide algo especifico para la semana siguiente. Eso es lo que hay que hacer.""")

post("tiktoks-de-mis-canciones", f"""## 📱  TIKTOKS CON SUS CANCIONES

**Que se sube**
> El link de tu TikTok usando cualquier cancion de Frank.

**Como se vota**
> Un toque en el ❤️.

**Que pasa con el tuyo**
> Frank los califica del 1 al 10 en el live.
> **El que saque 10 lo sube a su cuenta principal.**""")

post("covers-y-versos", """## 🎤  COVERS Y VERSOS

**Que se sube**
> Tu version cantada, rapeada o tocada de una cancion de Frank. Video o audio, los dos sirven.

**Como se vota**
> Un toque en el ❤️.

**Que pasa con el tuyo**
> Lo mejor de la semana suena en el live y queda en el video.

No tiene que estar perfecto. Tiene que ser tuyo.""")

post("hazle-tu-remix", """## 🎚️  HAZLE TU REMIX

**Que se sube**
> Tu version de un tema de Frank. Electronica, rap, acustica, lo que se te ocurra.

**De donde sacas el material**
> Los stems van fijados aca arriba apenas Frank los suelte.

**Que pasa con el tuyo**
> Si le gusta uno, **lo sacan juntos**.""")

post("preguntame", f"""## ❓  PREGUNTAS A FRANK

**Que se sube**
> Una pregunta por mensaje. Lo que sea.

**Como se vota**
> Un toque en el ❤️ de la pregunta que quieras que responda.

**Que pasa con la tuya**
> Las mas votadas suben solas a {ch('preguntas-mas-votadas')}.
> Esas son exactamente las que responde en el live, sin filtro.""")

post("ideas-para-videos", f"""## 💡  IDEAS PARA VIDEOS

**Que se sube**
> Una idea de video por mensaje.

**Como se vota**
> Un toque en el ❤️.

**Que pasa con la tuya**
> Las mas votadas suben solas a {ch('⭐・ideas-mas-votadas')}.
> **Lo mas votado lo hace.** Y si sale tu idea, tu nombre va en el video.""")

# ═══════════ EL SHOW
post("los-mejores-memes", f"""## 🏅  LOS MEJORES MEMES

Esto se llena solo. Todo meme de {ch('memes-de-frank')} que junte suficientes ❤️ aparece aca.

**De aca salen los memes que Frank reacciona en el video de la semana.**""")

post("preguntas-mas-votadas", f"""## 🔥  LAS MAS VOTADAS

Esto se llena solo. Las preguntas de {ch('preguntame')} que juntan ❤️ aparecen aca.

**Estas son las que responde en el live.**""")

post("⭐・ideas-mas-votadas", f"""## ⭐  LAS IDEAS QUE GANARON

Esto se llena solo. Las ideas de {ch('ideas-para-videos')} que juntan ❤️ aparecen aca.

**Esto es lo que viene.**""")

post("🙋・pide-tu-turno", """## 🙋  PIDE TU TURNO

**Para que es**
> Para subir al 🎭 Escenario durante el live y hablar con Frank.

**Como se pide**
> Escribe tu nombre y en una linea que vas a hacer.
> Ejemplo: `Camila · le quiero cantar Saname`

**Como funciona la fila**
> 1. Escribes aca. La fila no tiene limite, entran todos.
> 2. Cuando se acerca tu turno, te llaman a 🪑 Sala de espera.
> 3. Te suben al escenario. Tienes 60 segundos.

Mientras esperas puedes escuchar todo. Tu microfono se abre solo cuando te toca.""")

print("bienvenida, estudio y show listos")

# -*- coding: utf-8 -*-
from api import req, load, GUILD
C = load("channels.json")
def ch(n): return f"<#{C[n]}>"

def post(channel, content, pin=False, reactions=()):
    m = req("POST", f"/channels/{C[channel]}/messages", {"content": content})
    if pin:
        req("PUT", f"/channels/{C[channel]}/pins/{m["id"]}", None, reason="Fijado de montaje")
    for e in reactions:
        req("PUT", f"/channels/{C[channel]}/messages/{m['id']}/reactions/{e}/@me")
    return m["id"]

# ───────── BIENVENIDA
post("bienvenida", f"""# BIENVENIDO A LOWERS 🐺

Esto no es un grupo de fans. Es donde se decide lo que hago.

Los memes que reacciono salen de aca. Las preguntas que respondo salen de aca. Lo que subo lo eligen ustedes aca. Y lo que todavia no sale, se escucha aca primero.

Tres cosas y nada mas:

**1 · Aca se entera primero.** Lo que no salio todavia se escucha adentro.
**2 · Aca se sube, no se mira.** El que sube memes, covers, TikToks y preguntas es el que aparece en los videos.
**3 · Aca se sube de rango.** Mientras mas aportas, mas subes. No es por hablar, es por aportar.""", pin=True)

post("bienvenida", """## LAS REGLAS

**1 · Respeto.** Se puede discutir, no se puede humillar. Nada de racismo, homofobia ni acoso.
**2 · Nada de spam.** Ni links raros, ni promocion de tu canal, ni publicidad por privado.
**3 · Cada cosa en su canal.** Los memes no van en general.
**4 · Nada de filtrar.** Lo que se escucha adentro se queda adentro.
**5 · Mayores de 13.** Es la regla de Discord, no la mia.
**6 · Yo nunca te escribo primero por privado.** Si alguien con mi nombre te escribe pidiendo algo, es una estafa. Reportalo.
**7 · Lo que subes, lo puedo usar.** Los memes, covers, clips y TikToks que subas aca los puedo mostrar en mis videos y en mis redes, con tu nombre.

El que rompe una: aviso, silencio, y a la tercera afuera.""", pin=True)

post("bienvenida", f"""## EL MAPA

**🐺 LOWERS** · el chat. {ch('general')} para lo que sea, {ch('musica')} para hablar de canciones, {ch('random')} para todo lo demas. Y dos salas de voz: Mi Casa siempre abierta, y Crear sala para armarte la tuya.

**🎙️ EL ESTUDIO** · de aca sale el contenido.
{ch('memes-de-frank')} · sube tus memes, los mas votados los reacciono
{ch('tiktoks-de-mis-canciones')} · el que saque 10 lo subo a mi cuenta
{ch('covers-y-versos')} · cantala y entras al live
{ch('hazle-tu-remix')} · haz tu version, si me gusta la sacamos juntos
{ch('preguntame')} · las mas votadas las respondo
{ch('ideas-para-videos')} · lo mas votado lo hago

**📡 LOW ARMY** · los que hacen clips mios y van camino a cobrar por hacerlo. Empieza en {ch('empieza-aqui')}.

**🏆 RANKINGS** · tu LOW SCORE y los 15 rangos, en {ch('ranking-general')}.

**🔒 EL CIRCULO** · los 50 que mas aportan cada mes. Se entra y se sale.

Pasa por {ch('elige-tus-roles')} y marca que avisos quieres.""", pin=True)

# ───────── ELIGE TUS ROLES
post("elige-tus-roles", """## ELIGE TUS AVISOS

Aca marcas lo que quieres que te llegue. El que no marca nada, no recibe nada, y eso tambien esta bien.

🔔 **Lanzamientos** · cancion nueva, y aviso cuando prendo el live
🎬 **Mision** · cuando hay material nuevo para clipear
🎁 **Sorteos** · cuando regalo algo

Reacciona abajo con el aviso que quieras. Para sacartelo, quita la reaccion.""", pin=True, reactions=("%F0%9F%94%94", "%F0%9F%8E%AC", "%F0%9F%8E%81"))

# ───────── EL ESTUDIO
post("memes-de-frank", f"""Sube tu meme. **Uno por mensaje**, asi se vota mejor.

Se vota con 🐺. Todo lo que pasa los votos cae solo en {ch('los-mejores-memes')}, y de ahi salen los que reacciono en el live.

Cada semana pido algo especifico al final del live. Eso es lo que hay que hacer.""", pin=True)

post("tiktoks-de-mis-canciones", """Pega el link de tu TikTok. Vale cualquier cancion mia.

Los califico del 1 al 10 en el live. **El que saque 10 lo subo a mi cuenta.**""", pin=True)

post("covers-y-versos", """Cantala, rapeala o tocala. Video o audio, los dos sirven.

Lo que suene bien lo paso en el live.

No tiene que estar perfecto. Tiene que ser tuyo.""", pin=True)

post("hazle-tu-remix", """Haz tu version de mis canciones. Electronica, rap, acustica, lo que se te ocurra.

Los stems los voy a dejar fijados aca arriba.

**Si me gusta una, la sacamos juntos.**""", pin=True)

post("preguntame", f"""Una pregunta por mensaje. Pregunta lo que sea.

Se vota. Las mas votadas suben solas a {ch('preguntas-mas-votadas')}, y esas son las que respondo en el live.""", pin=True)

post("ideas-para-videos", """Propon un video. Una idea por mensaje.

La comunidad vota. **Lo mas votado lo hago.**

Si tu idea sale, tu nombre va en el video.""", pin=True)

# ───────── LOW ARMY
post("empieza-aqui", """# LOW ARMY

Esto es para el que hace clips mios y quiere llegar a cobrar por hacerlo.

Funciona al reves de como te lo venden en otros lados. **Aca se demuestra primero y se cobra despues.** Nadie cobra por entrar. Se cobra cuando ya probaste que sabes.""", pin=True)

post("empieza-aqui", """## LAS CINCO METAS

Se cuentan vistas verificadas, acumuladas de por vida, sumando todas tus cuentas registradas.

**Entrar** → `Clipper`. Se te abre la materia prima: raws, canciones, acapellas, portadas, hashtags.
**10.000** → `Clipper Verificado`. Color propio y canal privado de clippers.
**100.000** → `Clipper Avanzado`.
**500.000** → `Clipper Profesional`.
**1.000.000** → `Clipper Partner`. Aca se abre la zona de campanas pagas, el canal conmigo adentro, descuentos, regalos e invitaciones.

Entre los 10 mil y el millon no se regala nada, y es a proposito. Lo unico que hay es la tabla. Y la tabla la ve todo el mundo.""", pin=True)

post("empieza-aqui", """## LAS REGLAS

**1 · Tu cuenta tiene que dejar claro que no soy yo.** franklowclips, franklowfan, franklowcito, franklowdata, franklowbaby, todas sirven. "Frank Low" a secas, no.
**2 · Registra tu cuenta antes de subir.** Sin registrar, tus vistas no cuentan.
**3 · Entrega el clip dentro de los 30 minutos de publicado**, con captura de las vistas.
**4 · Las vistas que cuentan son las del dia 7.** Si borras el clip, esas vistas se te restan.
**5 · Vistas compradas, afuera.** Se nota en la razon entre vistas y me gusta.
**6 · No subas clips de otro clipper.**
**7 · Lo unico prohibido es dejarme mal.** Inventar, exagerar y hacer humor, todo bien. Dejarme mal, no.

Aprieta ✅ para aceptar y entrar.""", pin=True, reactions=("%E2%9C%85",))

post("registra-tu-cuenta", """Un mensaje con tres cosas: plataforma, tu @ y el link.

Ejemplo:
`TikTok · @franklowclips · tiktok.com/@franklowclips`

Puedes registrar varias cuentas y varias plataformas. Lo que no este registrado, no cuenta.""", pin=True)

post("entrega-de-clips", """Pega el link del clip **dentro de los 30 minutos de publicado**, con captura de las vistas.

Un clip por mensaje.

El revisor pone ✅ o ❌. El ✅ lo manda a la tabla y las vistas se cuentan solas al dia 7.""", pin=True)

post("materia-prima", """Aca va todo lo que necesitas para clipear: raws de los lives, canciones, acapellas, portadas, hashtags y los titulos que funcionan.

Solo lectura. Si falta algo, pidelo por ticket.""", pin=True)

# ───────── RANKINGS
post("ranking-general", """## LOW SCORE

Un solo numero. No mide quien habla mas, mide quien aporta mas.

Suma de cinco lados:
**Votos que recibes** en memes, preguntas e ideas · lo que mas pesa
**Vistas que generas** como clipper · pesa fuerte
**Asistencia al live** · pesa medio
**Minutos en voz** · pesa poco
**Mensajes** · lo que menos pesa, y con tope diario""", pin=True)

post("ranking-general", """## LOS 15 RANGOS

`01` Recluta **[RCT]**
`02` Soldado **[SLD]**
`03` Cabo **[CBO]**
`04` Sargento **[SGT]**
`05` Sargento Mayor **[SGM]**
`06` Subteniente **[STE]**
`07` Teniente **[TTE]**
`08` Capitan **[CAP]**
`09` Comandante **[CMD]**
`10` Coronel **[CNL]**
`11` General **[GRL]**
`12` Maestro **[MTR]**
`13` Leyenda **[LYD]**
`14` Legendario **[LGD]**
`15` DIOS **[DIOS]**

La placa se te pone al lado del nombre, en cada mensaje y en la lista de miembros.

Y el dia 1 de cada mes, los 50 con mas LOW SCORE entran a **EL CIRCULO**. Los que bajaron, salen. Se pelea todos los meses.""", pin=True)

# ───────── CIRCULO
post("circulo", """Los 50 que mas aportaron el mes pasado.

Aca se habla directo conmigo, y aca pregunto lo que no pregunto en publico.

Se recalcula el dia 1 de cada mes. Se entra y se sale.""", pin=True)
post("primicias", """Lo que todavia no salio.

Si algo de aca sale para afuera, se pierde el acceso y no se vuelve a entrar.""", pin=True)

# ───────── STAFF
post("staff", f"""## MANUAL DEL STAFF

**Quien hace que**
`Admin` · todo.
`Mod` · avisos, silencios, borrar mensajes.
`Revisor` · pone ✅ o ❌ en {ch('entrega-de-clips')}. Nada mas.

**La escalera**
1 · Aviso en el canal.
2 · Silencio de 1 hora.
3 · Silencio de 24 horas.
4 · Expulsion.
5 · Baneo, y lo firma un Admin. Nunca un Mod solo.

Todo queda en {ch('registro')}. Las apelaciones entran por ticket, nunca por privado.

**Dos reglas del equipo**
1 · Ningun mod promociona su propio grupo adentro del servidor.
2 · Si hay duda, se pregunta aca antes de actuar.

**Lo que nunca se hace**
Escribir por privado haciendose pasar por Frank. Prometer premios que no estan anunciados. Dar acceso a {ch('primicias')} a alguien que no esta en El Circulo.""", pin=True)

print("textos publicados y fijados")

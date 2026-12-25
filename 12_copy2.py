# -*- coding: utf-8 -*-
from api import req, load
C = load("channels.json")
def ch(n): return f"<#{C[n]}>"
def post(canal, texto, fijar=True, reacciones=()):
    m = req("POST", f"/channels/{C[canal]}/messages", {"content": texto})
    if fijar:
        try: req("PUT", f"/channels/{C[canal]}/pins/{m['id']}", None, reason="Instrucciones")
        except RuntimeError: pass
    for e in reacciones:
        req("PUT", f"/channels/{C[canal]}/messages/{m['id']}/reactions/{e}/@me")
    return m["id"]

# Reacciones del canal de avisos
msgs = req("GET", f"/channels/{C['elige-tus-roles']}/messages?limit=5")
for e in ("%F0%9F%94%94", "%F0%9F%8E%AC", "%F0%9F%8E%81"):
    req("PUT", f"/channels/{C['elige-tus-roles']}/messages/{msgs[0]['id']}/reactions/{e}/@me")

# ═══════════ LOW ARMY
post("empieza-aqui", """# 📡  LOW ARMY

Esto es para el que hace clips de Frank y quiere llegar a cobrar por hacerlo.

Funciona al reves de como te lo venden en otros lados.
**Aca se demuestra primero y se cobra despues.** Nadie cobra por entrar. Se cobra cuando ya probaste que sabes.""")

post("empieza-aqui", """## 🎯  LAS CINCO METAS

Se cuentan vistas verificadas, acumuladas de por vida, sumando todas tus cuentas registradas.

> **Entrar** → `Clipper`
> Se te abre todo el material: raws, canciones, acapellas, portadas, hashtags.

> **10.000 vistas** → `Clipper Verificado`
> Color propio y canal privado de clippers.

> **100.000 vistas** → `Clipper Avanzado`

> **500.000 vistas** → `Clipper Profesional`

> **1.000.000 vistas** → `Clipper Partner`
> Aca se abre la zona de campanas pagas, el canal con Frank adentro, descuentos, regalos e invitaciones.

Entre los 10 mil y el millon no se regala nada, y es a proposito.
Lo unico que hay es la tabla. Y la tabla la ve todo el mundo.""")

post("empieza-aqui", """## 📋  LAS REGLAS

**1 · Tu cuenta tiene que dejar claro que no eres Frank**
> `franklowclips`, `franklowfan`, `franklowcito`, `franklowdata`, `franklowbaby`, todas sirven.
> `Frank Low` a secas, no.

**2 · Registra tu cuenta antes de subir**
> Lo que no este registrado no cuenta.

**3 · Entrega el clip dentro de los 30 minutos de publicado**
> Con captura de las vistas.

**4 · Las vistas que cuentan son las del dia 7**
> Si borras el clip, esas vistas se te restan de la tabla.

**5 · Vistas compradas, afuera**
> Se nota en la relacion entre vistas y me gusta.

**6 · No subas clips de otro clipper**

**7 · Lo unico prohibido es dejarlo mal**
> Inventar, exagerar y hacer humor, todo bien. Dejarlo mal, no.

**Toca el ✅ para aceptar y entrar.**""", reacciones=("%E2%9C%85",))

post("registra-tu-cuenta", """## 🪪  REGISTRA TU CUENTA

Un mensaje con tres cosas: plataforma, tu usuario y el link.

> `TikTok · @franklowclips · tiktok.com/@franklowclips`

Puedes registrar varias cuentas y varias plataformas, un mensaje por cada una.
**Lo que no este registrado no suma vistas.**""")

post("entrega-de-clips", """## 📤  ENTREGA DE CLIPS

**Que se entrega**
> El link del clip, **dentro de los 30 minutos de publicado**, con una captura de las vistas.
> Un clip por mensaje.

**Que pasa despues**
> El revisor pone ✅ o ❌.
> El ✅ manda el clip a la tabla y las vistas se cuentan solas al dia 7.""")

post("materia-prima", """## 📦  MATERIA PRIMA

Todo lo que necesitas para clipear, en un solo lugar:
> Raws de los lives · canciones y acapellas · portadas · hashtags que funcionan

Solo lectura. Si falta algo, pidelo por ticket.""")

post("tabla-de-clippers", """## 📊  LA TABLA

Se actualiza sola.
> **Vistas de por vida** · lo que define tu rango
> **Top del mes** · se reinicia el dia 1

El que cruza una meta sube de rango solo, y se anuncia en publico.""")

post("zona-partners", """## 💰  ZONA PARTNERS

Llegaste al millon. Aca cambia el juego.

> Campanas pagas por vistas
> Canal directo con Frank
> Descuentos, regalos e invitaciones a eventos

Las condiciones de cada campana se publican aca antes de empezar.""")

# ═══════════ RANKINGS
post("ranking-general", """## 📈  LOW SCORE

Un solo numero. No mide quien habla mas, mide **quien aporta mas**.

**De donde sale**
> ❤️ **Votos que recibes** en memes, preguntas e ideas · lo que mas pesa
> 📡 **Vistas que generas** como clipper · pesa fuerte
> 🎭 **Asistencia al live** · pesa medio
> 🔊 **Minutos en voz** · pesa poco
> 💬 **Mensajes** · lo que menos pesa, y con tope diario

Asi nadie sube solo por escribir mucho.""")

post("ranking-general", """## 🎖️  LOS 15 RANGOS

> `01` **Recluta** ・ `[RCT]`
> `02` **Soldado** ・ `[SLD]`
> `03` **Cabo** ・ `[CBO]`
> `04` **Sargento** ・ `[SGT]`
> `05` **Sargento Mayor** ・ `[SGM]`
> `06` **Subteniente** ・ `[STE]`
> `07` **Teniente** ・ `[TTE]`
> `08` **Capitan** ・ `[CAP]`
> `09` **Comandante** ・ `[CMD]`
> `10` **Coronel** ・ `[CNL]`
> `11` **General** ・ `[GRL]`
> `12` **Maestro** ・ `[MTR]`
> `13` **Leyenda** ・ `[LYD]`
> `14` **Legendario** ・ `[LGD]`
> `15` **DIOS** ・ `[DIOS]`

La placa se te pone al lado del nombre, en cada mensaje y en la lista de miembros.

**Y el dia 1 de cada mes**, los 50 con mas LOW SCORE entran a EL CIRCULO.
Los que bajaron, salen. Se pelea todos los meses.""")

post("salon-de-la-fama", """## 👑  SALON DE LA FAMA

Los primeros de cada mes quedan aca.

Esto no se borra nunca.""")

# ═══════════ CIRCULO
post("circulo", """## ✨  EL CIRCULO

Los 50 que mas aportaron el mes pasado.

Aca se habla directo con Frank, y aca pregunta lo que no pregunta en publico.

Se recalcula el dia 1 de cada mes. Se entra y se sale.""")

post("primicias", """## 🎁  PRIMICIAS

Lo que todavia no sale.

**Si algo de aca sale para afuera, se pierde el acceso y no se vuelve a entrar.**""")

# ═══════════ STAFF
post("staff", f"""## 🛠️  MANUAL DEL STAFF

**Quien hace que**
> `Admin` · todo
> `Mod` · avisos, silencios, borrar mensajes
> `Revisor` · pone ✅ o ❌ en {ch('entrega-de-clips')}, nada mas

**La escalera**
> 1 · Aviso en el canal
> 2 · Silencio de 1 hora
> 3 · Silencio de 24 horas
> 4 · Expulsion
> 5 · Baneo, y lo firma un Admin, nunca un Mod solo

**Falta de respeto grave: expulsion directa.** Racismo, homofobia, acoso o burla al fisico de alguien no pasan por la escalera.

Todo queda en {ch('registro')}. Las apelaciones entran por ticket, nunca por privado.

**Dos reglas del equipo**
> 1 · Ningun mod promociona su propio grupo adentro del servidor.
> 2 · Si hay duda, se pregunta aca antes de actuar.

**Lo que nunca se hace**
> Escribir por privado haciendose pasar por Frank.
> Prometer premios que no estan anunciados.
> Dar acceso a {ch('primicias')} a alguien que no esta en El Circulo.""")

print("low army, rankings, circulo y staff listos")

from api import req, bits, save, load, GUILD
R = load("roles.json")
EVERYONE = GUILD

READ   = bits("VIEW_CHANNEL","READ_MESSAGE_HISTORY")
TALK   = bits("SEND_MESSAGES","ADD_REACTIONS","EMBED_LINKS","ATTACH_FILES","USE_EXTERNAL_EMOJIS")
SEND   = bits("SEND_MESSAGES")
VIEW   = bits("VIEW_CHANNEL")
REACT  = bits("ADD_REACTIONS")
THREAD = bits("CREATE_PUBLIC_THREADS","SEND_MESSAGES_IN_THREADS")

def ow(rid, allow=0, deny=0):
    return {"id": rid, "type": 0, "allow": str(allow), "deny": str(deny)}

STAFF_VIEW = [ow(R["Admin"], READ | TALK), ow(R["Mod"], READ | TALK)]

PLAN = [
 ("📌・ENTRADA", [], [
   ("bienvenida", "text", "Lee las reglas y aceptalas. Es la unica puerta: sin aceptar no se ve nada mas.", 0, [ow(EVERYONE, deny=SEND | THREAD | REACT)]),
   ("anuncios", "news", "Lives, lanzamientos y ganadores. Aca escribo solo yo.", 0, [ow(EVERYONE, deny=SEND | THREAD)]),
   ("elige-tus-roles", "text", "Marca que avisos quieres recibir: Lanzamientos, Mision de clips y Sorteos. El que no marca nada, no recibe nada.", 0, [ow(EVERYONE, deny=SEND | THREAD)]),
 ]),
 ("🐺・LOWERS", [], [
   ("general", "text", "El chat de todos. Aca se habla de lo que sea.", 3, []),
   ("musica", "text", "Que estas escuchando, que te gusto y que no. Canciones mias y de quien sea.", 3, []),
   ("random", "text", "Lo que no calza en ningun otro lado. Aca va todo lo demas.", 3, []),
   ("Mi Casa", "voice", None, 0, []),
   ("Crear sala", "voice", None, 0, []),
 ]),
 ("🎙️・EL ESTUDIO", [], [
   ("memes-de-frank", "text", "Sube tus memes mios. Cada uno se vota. Los mas votados los reacciono en el live.", 30, []),
   ("los-mejores-memes", "text", "Automatico. Todo meme que pase los votos cae aca solo. De aca salen los del video.", 0, [ow(EVERYONE, allow=REACT, deny=SEND | THREAD)]),
   ("tiktoks-de-mis-canciones", "text", "Tu TikTok con mi cancion. Los califico del 1 al 10 en el live, y el que saque 10 lo subo a mi cuenta.", 60, []),
   ("covers-y-versos", "text", "Cantala, rapeala o tocala. Lo que suene bien entra al live.", 60, []),
   ("hazle-tu-remix", "text", "Los stems estan fijados arriba. Haz tu version, electronica, rap, lo que sea. Si me gusta una, la sacamos juntos.", 60, []),
   ("preguntame", "text", "Deja tu pregunta. Se vota. Las mas votadas las respondo en el live.", 60, []),
   ("preguntas-mas-votadas", "text", "Automatico. Las preguntas que pasaron los votos, de mas a menos.", 0, [ow(EVERYONE, allow=REACT, deny=SEND | THREAD)]),
   ("ideas-para-videos", "text", "Propon un video. La comunidad vota. Lo mas votado lo hago.", 120, []),
 ]),
 ("📡・LOW ARMY", [ow(EVERYONE, deny=VIEW), ow(R["Clipper"], allow=READ), ow(R["Revisor"], allow=READ | TALK)] + STAFF_VIEW, [
   ("empieza-aqui", "text", "Como entrar a LOW ARMY, las reglas y las cinco metas. Aca se demuestra primero y se cobra despues.", 0, [ow(EVERYONE, allow=READ, deny=SEND | THREAD | REACT)]),
   ("materia-prima", "text", "Raws, canciones, acapellas, portadas y hashtags. Solo lectura.", 0, [ow(R["Clipper"], allow=READ | REACT, deny=SEND | THREAD)]),
   ("registra-tu-cuenta", "text", "Registra la cuenta desde la que vas a subir clips. Sin registrar, tus vistas no cuentan.", 600, [ow(R["Clipper"], allow=READ | TALK)]),
   ("entrega-de-clips", "text", "Pega el link dentro de los 30 minutos de publicado, con captura de las vistas.", 30, [ow(R["Clipper"], allow=READ | TALK)]),
   ("tabla-de-clippers", "text", "La tabla. Vistas de por vida y top del mes. Se actualiza sola.", 0, [ow(R["Clipper"], allow=READ, deny=SEND | THREAD)]),
   ("zona-partners", "text", "Desde el millon de vistas verificadas. Campanas pagas y canal directo conmigo.", 0, [ow(EVERYONE, deny=VIEW), ow(R["Clipper"], deny=VIEW), ow(R["Clipper Partner"], allow=READ | TALK)]),
 ]),
 ("🏆・RANKINGS", [], [
   ("ranking-general", "text", "El LOW SCORE de todos. Quien aporta mas, no quien habla mas.", 0, [ow(EVERYONE, allow=REACT, deny=SEND | THREAD)]),
   ("salon-de-la-fama", "text", "Los primeros de cada mes. Esto no se borra nunca.", 0, [ow(EVERYONE, allow=REACT, deny=SEND | THREAD)]),
 ]),
 ("🔒・EL CIRCULO", [ow(EVERYONE, deny=VIEW), ow(R["El Circulo"], allow=READ | TALK)] + STAFF_VIEW, [
   ("circulo", "text", "Los 50 con mas LOW SCORE del mes. Se entra y se sale el dia 1.", 0, []),
   ("primicias", "text", "Lo que no salio todavia. Si sale de aca, se pierde el acceso.", 0, []),
 ]),
 ("🛠️・STAFF", [ow(EVERYONE, deny=VIEW)] + STAFF_VIEW, [
   ("staff", "text", "Coordinacion del equipo.", 0, []),
   ("registro", "text", "Registro automatico de todo lo que pasa en el servidor.", 0, []),
   ("tickets", "text", "Premios, apelaciones y alta de Partners.", 0, []),
   ("cola-de-moderacion", "text", "Clips marcados por el bot y casos para revisar.", 0, [ow(R["Revisor"], allow=READ | TALK)]),
 ]),
]

TYPES = {"text": 0, "voice": 2, "news": 5}
chans = {}
for cat_name, cat_ow, children in PLAN:
    cat = req("POST", f"/guilds/{GUILD}/channels",
              {"name": cat_name, "type": 4, "permission_overwrites": cat_ow}, reason="Montaje LOWERS")
    chans[cat_name] = cat["id"]
    print(f"\n[{cat_name}]  {cat['id']}")
    for name, kind, topic, slow, cow in children:
        body = {"name": name, "type": TYPES[kind], "parent_id": cat["id"],
                "permission_overwrites": cow}
        if topic:
            body["topic"] = topic
        if slow:
            body["rate_limit_per_user"] = slow
        c = req("POST", f"/guilds/{GUILD}/channels", body, reason="Montaje LOWERS")
        chans[name] = c["id"]
        print(f"   {c['id']}  {name}")

save("channels.json", chans)
print(f"\n{len(chans)} objetos creados")

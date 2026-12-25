from api import req, load, GUILD
C = load("channels.json")

# 1) Ajustes del servidor, apuntando a los canales nuevos
for locale in ("es-419", "es-ES"):
    try:
        req("PATCH", f"/guilds/{GUILD}", {
            "rules_channel_id": C["bienvenida"],
            "public_updates_channel_id": C["registro"],
            "system_channel_id": C["general"],
            "default_message_notifications": 1,   # solo menciones
            "explicit_content_filter": 2,
            "preferred_locale": locale,
        }, reason="Ajustes LOWERS")
        print("ajustes aplicados con locale", locale)
        break
    except RuntimeError as e:
        print("falla con", locale, str(e)[:120])

# 2) Borrar los canales y categorias de la plantilla
OLD = {
    "1585846933916749996": "rules",
    "1585808771693805639": "bienvenida-y-reglas (viejo)",
    "1585808771693805640": "anuncios (viejo)",
    "1585808771693805642": "general (viejo)",
    "1585808771693805643": "eventos",
    "1585808771693805644": "ideas-y-opiniones",
    "1585808771693805646": "Conversemos (voz)",
    "1585808771693805638": "Informacion (cat)",
    "1585808771693805641": "Canales de texto (cat)",
    "1585808771693805645": "Canales de voz (cat)",
}
for cid, name in OLD.items():
    try:
        req("DELETE", f"/channels/{cid}", reason="Limpieza de plantilla")
        print("borrado:", name)
    except RuntimeError as e:
        print("NO borrado:", name, str(e)[:120])

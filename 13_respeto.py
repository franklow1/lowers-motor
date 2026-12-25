# -*- coding: utf-8 -*-
from api import req, load, GUILD
R, C = load("roles.json"), load("channels.json")
EXEMPT = [R["Admin"], R["Mod"]]
ALERT = {"type": 2, "metadata": {"channel_id": C["registro"]}}
def block(msg): return {"type": 1, "metadata": {"custom_message": msg}}

# 1) Regla de respeto en castellano, apuntada al ataque a personas
try:
    req("POST", f"/guilds/{GUILD}/auto-moderation/rules", {
      "name": "Faltas de respeto",
      "event_type": 1, "trigger_type": 1,
      "trigger_metadata": {"keyword_filter": [
        "matate", "matate*", "*andate a morir*", "*muerete*", "*ojala te mueras*",
        "*retrasado*", "*retrasada*", "*subnormal*", "*mogolico*", "*mongolico*",
        "*deforme*", "*callate gorda*", "*callate gordo*", "*eres un asco*",
        "*nadie te quiere*", "*cerda asquerosa*", "*cerdo asqueroso*"]},
      "actions": [block("Aca no se falta el respeto. Esa es la regla 1."), ALERT],
      "enabled": True, "exempt_roles": EXEMPT}, reason="Respeto")
    print("regla de respeto creada")
except RuntimeError as e:
    print("respeto NO:", str(e)[:200])

# 2) Puerta: aceptar las reglas antes de poder participar
g = req("GET", f"/guilds/{GUILD}")
feats = set(g.get("features", []))
feats.add("MEMBER_VERIFICATION_GATE_ENABLED")
try:
    req("PATCH", f"/guilds/{GUILD}", {"features": sorted(feats)}, reason="Puerta de reglas")
    print("feature activada")
except RuntimeError as e:
    print("feature:", str(e)[:200])

try:
    req("PATCH", f"/guilds/{GUILD}/member-verification", {
      "enabled": True,
      "description": "Antes de entrar a LOWERS, lee esto. Es corto.",
      "form_fields": [{
        "field_type": "TERMS", "required": True,
        "label": "Acepto las reglas de LOWERS",
        "values": [
          "Respeto siempre. Nada de racismo, homofobia, acoso ni burlas al fisico de nadie.",
          "Nada de spam, links raros ni promocion de tu canal.",
          "Cada cosa en su canal: los memes en el de memes, las preguntas en el de preguntas.",
          "Lo que se escucha antes de tiempo no sale del servidor.",
          "Frank nunca te escribe primero por privado. Si pasa, es una estafa.",
          "Lo que subes aca, Frank lo puede usar en sus videos y redes, con tu nombre.",
        ]}]}, reason="Puerta de reglas")
    print("puerta de reglas activada")
except RuntimeError as e:
    print("puerta NO:", str(e)[:300])

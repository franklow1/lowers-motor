from api import req, load, GUILD
R, C = load("roles.json"), load("channels.json")
EXEMPT = [R["Admin"], R["Mod"], R["Revisor"]]
ALERT = {"type": 2, "metadata": {"channel_id": C["registro"]}}

def block(msg):
    return {"type": 1, "metadata": {"custom_message": msg}}

RULES = [
 {"name": "Anti spam", "event_type": 1, "trigger_type": 3, "trigger_metadata": {},
  "actions": [block("Eso se vio como spam. Si fue error, avisale a un mod."), ALERT],
  "enabled": True, "exempt_roles": EXEMPT},
 {"name": "Menciones masivas", "event_type": 1, "trigger_type": 5,
  "trigger_metadata": {"mention_total_limit": 6},
  "actions": [block("Demasiadas menciones en un mensaje."), ALERT],
  "enabled": True, "exempt_roles": EXEMPT},
 {"name": "Insultos de odio", "event_type": 1, "trigger_type": 4,
  "trigger_metadata": {"presets": [3]},
  "actions": [block("Eso no va aca."), ALERT],
  "enabled": True, "exempt_roles": EXEMPT},
 {"name": "Estafas y falsos Nitro", "event_type": 1, "trigger_type": 1,
  "trigger_metadata": {"keyword_filter": [
      "*discord.gift*", "*dlscord*", "*discorcl*", "*nitro gratis*", "*free nitro*",
      "*steamcommunity.ru*", "*regalo de nitro*", "*click aqui para reclamar*"]},
  "actions": [block("Ese link es una estafa. Frank nunca escribe primero por privado."), ALERT],
  "enabled": True, "exempt_roles": EXEMPT},
]

for r in RULES:
    try:
        out = req("POST", f"/guilds/{GUILD}/auto-moderation/rules", r, reason="AutoMod LOWERS")
        print("ok:", out["name"])
    except RuntimeError as e:
        print("falla:", r["name"], str(e)[:220])

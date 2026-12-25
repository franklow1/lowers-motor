from api import req, bits, save, GUILD

# (nombre, color hex, hoist, permisos)
ROLES = [
    ("Admin",                0xFF0033, True,  bits("MANAGE_CHANNELS","MANAGE_ROLES","MANAGE_GUILD","KICK_MEMBERS","BAN_MEMBERS","MANAGE_MESSAGES","MODERATE_MEMBERS","MANAGE_NICKNAMES","VIEW_AUDIT_LOG","MANAGE_EVENTS","MENTION_EVERYONE","MANAGE_WEBHOOKS","MANAGE_THREADS","MANAGE_EXPRESSIONS","MUTE_MEMBERS","DEAFEN_MEMBERS","MOVE_MEMBERS")),
    ("Mod",                  0xFF7A00, True,  bits("KICK_MEMBERS","MANAGE_MESSAGES","MODERATE_MEMBERS","MANAGE_NICKNAMES","VIEW_AUDIT_LOG","MANAGE_THREADS","MENTION_EVERYONE","MUTE_MEMBERS","DEAFEN_MEMBERS","MOVE_MEMBERS")),
    ("Revisor",              0x00C2A8, True,  0),
    ("Fundador",             0xF5C542, True,  0),
    ("El Circulo",           0xB388FF, True,  0),
    ("Clipper Partner",      0xFFD700, True,  0),
    ("Clipper Profesional",  0xC0C0C0, False, 0),
    ("Clipper Avanzado",     0xCD7F32, False, 0),
    ("Clipper Verificado",   0x4FC3F7, False, 0),
    ("Clipper",              0x78909C, False, 0),
    ("15 · DIOS",            0xFFFFFF, False, 0),
    ("14 · Legendario",      0x8E44AD, False, 0),
    ("13 · Leyenda",         0x9B59B6, False, 0),
    ("12 · Maestro",         0xE74C3C, False, 0),
    ("11 · General",         0xE67E22, False, 0),
    ("10 · Coronel",         0xF1C40F, False, 0),
    ("09 · Comandante",      0x27AE60, False, 0),
    ("08 · Capitan",         0x2ECC71, False, 0),
    ("07 · Teniente",        0x16A085, False, 0),
    ("06 · Subteniente",     0x1ABC9C, False, 0),
    ("05 · Sargento Mayor",  0x2980B9, False, 0),
    ("04 · Sargento",        0x3498DB, False, 0),
    ("03 · Cabo",            0x7F8C8D, False, 0),
    ("02 · Soldado",         0x95A5A6, False, 0),
    ("01 · Recluta",         0x99AAB5, False, 0),
    ("Lanzamientos",         0x000000, False, 0),
    ("Mision",               0x000000, False, 0),
    ("Sorteos",              0x000000, False, 0),
]

out = {}
for name, color, hoist, perms in ROLES:
    r = req("POST", f"/guilds/{GUILD}/roles", {
        "name": name, "color": color, "hoist": hoist,
        "permissions": str(perms), "mentionable": False,
    }, reason="Montaje LOWERS")
    out[name] = r["id"]
    print(f"{r['id']}  {name}")

save("roles.json", out)
print(f"\n{len(out)} roles creados")

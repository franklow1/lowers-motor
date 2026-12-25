from api import req, load, GUILD
order = ["Sorteos","Mision","Lanzamientos","01 · Recluta","02 · Soldado","03 · Cabo",
"04 · Sargento","05 · Sargento Mayor","06 · Subteniente","07 · Teniente","08 · Capitan",
"09 · Comandante","10 · Coronel","11 · General","12 · Maestro","13 · Leyenda",
"14 · Legendario","15 · DIOS","Clipper","Clipper Verificado","Clipper Avanzado",
"Clipper Profesional","Clipper Partner","El Circulo","Fundador","Revisor","Mod","Admin"]
roles = load("roles.json")
payload = [{"id": roles[n], "position": i + 1} for i, n in enumerate(order)]
try:
    req("PATCH", f"/guilds/{GUILD}/roles", payload, reason="Orden de jerarquia")
    print("posiciones aplicadas")
except RuntimeError as e:
    print("NO se pudo:", str(e)[:200])

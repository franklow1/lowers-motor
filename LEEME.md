# LOWERS · el Discord de Frank Low

Servidor `1585808767357030403` · bot **LOWBOT** `1585845727974924351`
Entrada: **franklow.com** · o https://discord.gg/nMaFbgTyDX

---

## El motor

`motor.py` es el corazón. Cada vuelta hace cuatro cosas:

1. **Los TOP tipo Reddit.** Lee los ❤️ de memes, preguntas e ideas, ordena de más a
   menos y reescribe el mensaje del TOP. Un meme sube y baja solo durante el día.
2. **El LOW SCORE.** Un ❤️ recibido vale 10 puntos, un mensaje vale 1 con tope de 30
   al día. El estado vive en `estado.json`.
3. **Los 15 rangos y la placa.** Reparte el rol que toca y escribe la placa en el
   apodo (`Allan [SGT]`). Al dueño del servidor Discord no le deja cambiar el apodo,
   y el motor lo ignora sin romperse.
4. **LOW ARMY** (`clippers.py`): registro de cuentas, conteo de vistas y la tabla.

Correrlo a mano: `python3 motor.py`. Es seguro repetirlo, no duplica nada.

## El reloj

`~/Library/LaunchAgents/com.franklow.lowers.plist` lo corre **cada 5 minutos**.

```bash
launchctl list | grep lowers      # ver si está cargado
tail -f ~/Documents/LOW/discord/motor.log   # ver qué hace
launchctl unload ~/Library/LaunchAgents/com.franklow.lowers.plist   # apagarlo
```

⚠️ **Solo corre con el Mac prendido.** Para que corra siempre hay que moverlo a una
nube. Google Apps Script **no sirve**: Discord le responde `403 código 40333` a los
servidores de Google en todos los endpoints de canales (probado el 25-12-2026; el
único que pasa es `/users/@me`). Queda `apps_script_lowers.js` como referencia, pero
sus disparadores están borrados. Las alternativas reales son Cloudflare Workers o
GitHub Actions, las dos gratis y las dos piden crear una cuenta.

## Cómo se cuentan las vistas, sin pagar nada

| Plataforma | Cómo |
|---|---|
| TikTok | se lee `playCount` de la página pública |
| YouTube | se lee `viewCount` de la página pública |
| Instagram y X | no se dejan leer: vale el número que escribe el clipper (`vistas: 12.500`) y que el revisor aprueba con ✅ |

La vista que cuenta es **la del día 7**. Si el clip desaparece dos revisiones
seguidas, se marca borrado y sus vistas se restan solas de la tabla.

## Los archivos

| Archivo | Qué es |
|---|---|
| `api.py` | cliente de la API de Discord, lee el token de `.token` |
| `motor.py` | el motor: TOP, LOW SCORE, rangos y placas |
| `clippers.py` | LOW ARMY: registro, vistas y tabla |
| `ranking.py` | la primera versión, solo los TOP. Ya la cubre `motor.py` |
| `01_roles.py` … `13_respeto.py` | el montaje del servidor, en orden |
| `roles.json` · `channels.json` | los IDs de todo |
| `estado.json` · `clippers.json` | lo que se va acumulando |
| `motor.log` | lo que hizo cada vuelta |

## Lo que todavía no mide el LOW SCORE

Los **minutos en voz**, porque Discord no los entrega por la API de lectura: haría
falta un bot encendido las 24 horas conectado a la puerta de eventos.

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
4. **Tres capas de ranking.** La tabla **del mes** (vuelve a cero el día 1), el
   leaderboard **de por vida** (nunca se reinicia, y de ahí sale el rango), y el
   **salón de la fama**, donde el número 1 de cada mes queda grabado para siempre.
5. **EL CÍRCULO en vivo.** Los 50 con más LOW SCORE tienen el rol, y se recalcula en
   cada vuelta. No hay corte mensual: si alguien te pasa, sales.
6. **LOW ARMY** (`clippers.py`): registro de cuentas, conteo de vistas y la tabla.

Nada en el servidor funciona por ciclos. Todo es continuo, como Reddit. El ritmo
semanal de los videos lo lleva Frank a mano, fuera del bot.

Correrlo a mano: `python3 motor.py`. Es seguro repetirlo, no duplica nada.

## El reloj

Corre en **GitHub Actions**, cada 5 minutos, siempre, sin depender del Mac.

- Repo: https://github.com/franklow1/lowers-motor
- Workflow: `.github/workflows/motor.yml`
- El token entra por el secreto `DISCORD_TOKEN`, nunca escrito en un archivo
- El estado (`estado.json` y `clippers.json`) se commitea de vuelta al repo en cada
  vuelta, que es como sobrevive entre ejecuciones

```bash
gh workflow run motor.yml        # dispararlo a mano
gh run list --workflow=motor.yml # ver las ultimas vueltas
gh run view <id> --log           # ver que hizo una
```

**El repo es publico a proposito.** En publico los minutos de Actions son gratis e
ilimitados; en privado GitHub cobra, y la cuenta tiene el cobro bloqueado. Verificado
antes de publicarlo: el token no aparece en ningun archivo del repo.

**El Mac no participa.** El motor corre solo en la nube. `vuelta.py` queda en el repo
por si alguna vez hay que dar una vuelta a mano desde el Mac (`python3 vuelta.py`), pero
no hay ningun reloj local prendido.

**Cuando dispara el cron.** A en punto y a y media, y cada corrida da 7 vueltas de 5 en 5,
o sea 30 minutos de cobertura. Medido el 25-12-2026: con `*/5` GitHub **no disparo ni una
vez** en hora y media; con `0` y `30` disparo a las 12:30 y a las 13:28, saltandose la
ventana de las 13:00. Por eso cada corrida cubre 30 minutos: si GitHub se salta una, el
hueco es corto. Y el primer disparo de un repo nuevo puede tardar varias horas en llegar.

**Google Apps Script no sirve.** Discord responde `403 codigo 40333` a los servidores
de Google en todos los endpoints de canales (probado el 25-12-2026; el unico que pasa
es `/users/@me`). Por eso el motor vive en GitHub.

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

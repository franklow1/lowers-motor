import json, os, time, urllib.request, urllib.error

BASE = "https://discord.com/api/v10"
DIR = os.path.dirname(os.path.abspath(__file__))
GUILD = "1585808767357030403"


def _token():
    """En la nube viene por variable de entorno. En el Mac, del archivo .token."""
    t = os.environ.get("DISCORD_TOKEN")
    if t:
        return t.strip()
    ruta = os.path.join(DIR, ".token")
    if os.path.exists(ruta):
        return open(ruta).read().strip()
    raise RuntimeError("No hay token: ni DISCORD_TOKEN ni el archivo .token")


TOKEN = _token()

def req(method, path, payload=None, reason=None):
    url = BASE + path
    data = json.dumps(payload).encode() if payload is not None else None
    for attempt in range(8):
        r = urllib.request.Request(url, data=data, method=method)
        r.add_header("Authorization", "Bot " + TOKEN)
        r.add_header("Content-Type", "application/json")
        r.add_header("User-Agent", "LOWERS-setup/1.0")
        if reason:
            r.add_header("X-Audit-Log-Reason", reason)
        try:
            with urllib.request.urlopen(r) as resp:
                body = resp.read()
                time.sleep(0.45)
                return json.loads(body) if body else None
        except urllib.error.HTTPError as e:
            body = e.read().decode()
            if e.code == 429:
                try:
                    wait = json.loads(body).get("retry_after", 2)
                except Exception:
                    wait = 2
                time.sleep(float(wait) + 0.5)
                continue
            if e.code >= 500:
                time.sleep(2)
                continue
            raise RuntimeError(f"{method} {path} -> {e.code} {body}")
    raise RuntimeError(f"{method} {path} -> agotados los reintentos")

P = {
    "CREATE_INSTANT_INVITE": 1 << 0, "KICK_MEMBERS": 1 << 1, "BAN_MEMBERS": 1 << 2,
    "ADMINISTRATOR": 1 << 3, "MANAGE_CHANNELS": 1 << 4, "MANAGE_GUILD": 1 << 5,
    "ADD_REACTIONS": 1 << 6, "VIEW_AUDIT_LOG": 1 << 7, "PRIORITY_SPEAKER": 1 << 8,
    "STREAM": 1 << 9, "VIEW_CHANNEL": 1 << 10, "SEND_MESSAGES": 1 << 11,
    "MANAGE_MESSAGES": 1 << 13, "EMBED_LINKS": 1 << 14, "ATTACH_FILES": 1 << 15,
    "READ_MESSAGE_HISTORY": 1 << 16, "MENTION_EVERYONE": 1 << 17,
    "USE_EXTERNAL_EMOJIS": 1 << 18, "CONNECT": 1 << 20, "SPEAK": 1 << 21,
    "MUTE_MEMBERS": 1 << 22, "DEAFEN_MEMBERS": 1 << 23, "MOVE_MEMBERS": 1 << 24,
    "USE_VAD": 1 << 25, "CHANGE_NICKNAME": 1 << 26, "MANAGE_NICKNAMES": 1 << 27,
    "MANAGE_ROLES": 1 << 28, "MANAGE_WEBHOOKS": 1 << 29, "MANAGE_EXPRESSIONS": 1 << 30,
    "USE_APPLICATION_COMMANDS": 1 << 31, "MANAGE_EVENTS": 1 << 33,
    "MANAGE_THREADS": 1 << 34, "CREATE_PUBLIC_THREADS": 1 << 35,
    "SEND_MESSAGES_IN_THREADS": 1 << 38, "MODERATE_MEMBERS": 1 << 40,
}

def bits(*names):
    v = 0
    for n in names:
        v |= P[n]
    return v

def save(name, obj):
    with open(os.path.join(DIR, name), "w") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)

def load(name):
    with open(os.path.join(DIR, name)) as f:
        return json.load(f)

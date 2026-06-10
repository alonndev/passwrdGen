import random

SIMBOLOS   = "!@#$%&*?_-+="
MAYUSCULAS = "ABCDEFGHJKLMNPQRSTUVWXYZ"
MINUSCULAS = "abcdefghjkmnpqrstuvwxyz"
NUMEROS    = "23456789"
LEET       = {"a": "4", "e": "3", "i": "1", "o": "0", "s": "$", "t": "7"}


def aplicar_leet(palabra):
    resultado = []
    for i, c in enumerate(palabra):
        l = c.lower()
        if l in LEET and random.random() > 0.45:
            resultado.append(LEET[l])
        elif i == 0:
            resultado.append(c.upper())
        else:
            resultado.append(c)
    return "".join(resultado)


def generar_desde_palabras(palabras, longitud, usar_mayus, usar_nums, usar_simbolos):
    if not palabras:
        return generar_aleatoria(longitud, usar_mayus, usar_nums, usar_simbolos)
    base = "".join(aplicar_leet(p) for p in palabras if p.strip())
    if usar_nums:
        base += random.choice(NUMEROS) + random.choice(NUMEROS)
    if usar_simbolos:
        base += random.choice(SIMBOLOS)
    if usar_mayus and base:
        base = base[0].upper() + base[1:]
    while len(base) < longitud:
        r = random.random()
        if usar_nums and r < 0.35:
            base += random.choice(NUMEROS)
        elif usar_simbolos and r < 0.55:
            base += random.choice(SIMBOLOS)
        else:
            base += random.choice(MINUSCULAS)
    return base


def generar_aleatoria(longitud, usar_mayus, usar_nums, usar_simbolos):
    chars     = MINUSCULAS
    requeridos = [random.choice(MINUSCULAS)]
    if usar_mayus:
        chars += MAYUSCULAS
        requeridos.append(random.choice(MAYUSCULAS))
    if usar_nums:
        chars += NUMEROS
        requeridos.append(random.choice(NUMEROS))
        requeridos.append(random.choice(NUMEROS))
    if usar_simbolos:
        chars += SIMBOLOS
        requeridos.append(random.choice(SIMBOLOS))
    contrasena = requeridos[:]
    while len(contrasena) < longitud:
        contrasena.append(random.choice(chars))
    random.shuffle(contrasena)
    return "".join(contrasena[:longitud])


def evaluar_fortaleza(contrasena):
    puntos = 0
    if len(contrasena) >= 12: puntos += 1
    if len(contrasena) >= 16: puntos += 1
    if any(c.isupper() for c in contrasena): puntos += 1
    if any(c.isdigit() for c in contrasena): puntos += 1
    if any(c in SIMBOLOS for c in contrasena): puntos += 1
    if puntos >= 5: return "Segura",  "#27500A", "#EAF3DE"
    if puntos >= 3: return "Media",   "#633806", "#FAEEDA"
    return             "Débil",   "#791F1F", "#FCEBEB"

from behave import given, when, then
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", ".."))

from generador_contrasenas.logica import (
    generar_aleatoria,
    generar_desde_palabras,
    evaluar_fortaleza,
)


def _generar(context):
    lon = getattr(context, "longitud", 12)
    may = getattr(context, "usar_mayus", True)
    num = getattr(context, "usar_nums", True)
    sim = getattr(context, "usar_simbolos", True)
    if getattr(context, "modo", "aleatorio") == "palabras":
        return generar_desde_palabras(getattr(context, "palabras", []), lon, may, num, sim)
    return generar_aleatoria(lon, may, num, sim)


# ── Given ──────────────────────────────────────────────────────────────────

@given("que solicito una contraseña de longitud mínima {longitud:d}")
def step_longitud(context, longitud):
    context.longitud = longitud
    context.modo = "aleatorio"

@given("que el modo es aleatorio")
def step_modo_aleatorio(context):
    context.modo = "aleatorio"
    context.longitud = getattr(context, "longitud", 12)

@given("que el modo es basado en palabras")
def step_modo_palabras(context):
    context.modo = "palabras"
    context.longitud = getattr(context, "longitud", 12)

@given("la opción de mayúsculas está activada")
def step_mayus(context):
    context.usar_mayus = True

@given("la opción de números está activada")
def step_nums(context):
    context.usar_nums = True

@given("la opción de símbolos está activada")
def step_simbolos(context):
    context.usar_simbolos = True

@given('las palabras base son "{palabras_raw}"')
def step_palabras(context, palabras_raw):
    context.palabras = [p.strip() for p in palabras_raw.split(",") if p.strip()]

@given("no se ingresan palabras base")
def step_sin_palabras(context):
    context.palabras = []

@given('que tengo la contraseña "{contrasena}"')
def step_contrasena_dada(context, contrasena):
    context.contrasena = contrasena


# ── When ───────────────────────────────────────────────────────────────────

@when("genero la contraseña")
def step_generar(context):
    context.contrasena = _generar(context)

@when("genero una segunda contraseña")
def step_generar_segunda(context):
    context.contrasena2 = _generar(context)

@when("evalúo su fortaleza")
def step_evaluar(context):
    context.fortaleza, _, _ = evaluar_fortaleza(context.contrasena)


# ── Then ───────────────────────────────────────────────────────────────────

@then("la contraseña tiene al menos {longitud:d} caracteres")
def step_check_longitud(context, longitud):
    assert len(context.contrasena) >= longitud, (
        f"Se esperaban al menos {longitud} caracteres, "
        f"pero la contraseña tiene {len(context.contrasena)}: '{context.contrasena}'"
    )

@then("la contraseña contiene al menos una letra mayúscula")
def step_check_mayus(context):
    assert any(c.isupper() for c in context.contrasena), (
        f"No hay mayúsculas en: '{context.contrasena}'"
    )

@then("la contraseña contiene al menos un número")
def step_check_nums(context):
    assert any(c.isdigit() for c in context.contrasena), (
        f"No hay números en: '{context.contrasena}'"
    )

@then("la contraseña contiene al menos un símbolo")
def step_check_simbolos(context):
    SIMBOLOS = "!@#$%&*?_-+="
    assert any(c in SIMBOLOS for c in context.contrasena), (
        f"No hay símbolos en: '{context.contrasena}'"
    )

@then('la contraseña no es igual a la palabra original "{palabra}"')
def step_check_no_igual(context, palabra):
    assert context.contrasena.lower() != palabra.lower(), (
        f"La contraseña no fue transformada: '{context.contrasena}'"
    )

@then('la fortaleza es "{esperada}"')
def step_check_fortaleza(context, esperada):
    assert context.fortaleza == esperada, (
        f"Se esperaba '{esperada}', pero fue '{context.fortaleza}' "
        f"para '{context.contrasena}'"
    )

@then("las dos contraseñas son diferentes")
def step_check_distintas(context):
    assert context.contrasena != context.contrasena2, (
        "Se generaron dos contraseñas idénticas consecutivamente."
    )

# language: es

Característica: Generador de Contraseñas Seguras
  Como usuario que quiere proteger sus cuentas en línea
  Quiero generar contraseñas seguras siguiendo el Manual de Contraseñas S3guR4$_
  Para reducir el riesgo de acceso no autorizado a mis cuentas

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 1: Generar contraseña basada en palabras
  # ─────────────────────────────────────────────────────────────

  Escenario: Generar contraseña a partir de una sola palabra
    Dado que el usuario abre la aplicación
    Y selecciona el modo "Basada en palabras"
    Y escribe la palabra "gato" en el campo Palabra 1
    Y establece la longitud mínima en 12 caracteres
    Cuando presiona el botón "Generar contraseña"
    Entonces la aplicación muestra una contraseña de al menos 12 caracteres
    Y la contraseña contiene la palabra transformada con sustituciones (por ejemplo "G4to")
    Y la contraseña incluye números y símbolos adicionales

  Escenario: Generar contraseña a partir de tres palabras
    Dado que el usuario abre la aplicación
    Y selecciona el modo "Basada en palabras"
    Y escribe "gato" en Palabra 1, "perro" en Palabra 2 y "pez" en Palabra 3
    Y establece la longitud mínima en 16 caracteres
    Cuando presiona el botón "Generar contraseña"
    Entonces la aplicación muestra una contraseña de al menos 16 caracteres
    Y las tres palabras están combinadas y transformadas en la contraseña

  Escenario: El usuario no ingresa palabras en modo palabras
    Dado que el usuario abre la aplicación
    Y selecciona el modo "Basada en palabras"
    Y deja todos los campos de palabras vacíos
    Cuando presiona el botón "Generar contraseña"
    Entonces la aplicación genera una contraseña aleatoria de al menos 12 caracteres
    Y la contraseña cumple con los parámetros seleccionados

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 2: Generar contraseña completamente aleatoria
  # ─────────────────────────────────────────────────────────────

  Escenario: Generar contraseña aleatoria con todas las opciones activas
    Dado que el usuario abre la aplicación
    Y selecciona el modo "Completamente aleatoria"
    Y tiene activadas las opciones de mayúsculas, números y símbolos
    Y establece la longitud mínima en 16 caracteres
    Cuando presiona el botón "Generar contraseña"
    Entonces la aplicación muestra una contraseña de exactamente 16 caracteres
    Y la contraseña contiene al menos una letra mayúscula
    Y la contraseña contiene al menos un número
    Y la contraseña contiene al menos un símbolo

  Escenario: Generar contraseña aleatoria solo con letras y números
    Dado que el usuario abre la aplicación
    Y selecciona el modo "Completamente aleatoria"
    Y tiene activadas las opciones de mayúsculas y números
    Y tiene desactivada la opción de símbolos
    Cuando presiona el botón "Generar contraseña"
    Entonces la contraseña contiene letras mayúsculas y minúsculas
    Y la contraseña contiene al menos un número
    Y la contraseña no contiene símbolos especiales

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 3: Ajustar la longitud de la contraseña
  # ─────────────────────────────────────────────────────────────

  Escenario: El usuario ajusta la longitud mínima a 12 caracteres
    Dado que el usuario abre la aplicación
    Cuando mueve el slider de longitud hasta el valor 12
    Entonces el indicador muestra "12 car."
    Y la próxima contraseña generada tendrá al menos 12 caracteres

  Escenario: El usuario ajusta la longitud mínima a 32 caracteres
    Dado que el usuario abre la aplicación
    Cuando mueve el slider de longitud hasta el valor 32
    Entonces el indicador muestra "32 car."
    Y la próxima contraseña generada tendrá al menos 32 caracteres

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 4: Ver múltiples variantes de contraseña
  # ─────────────────────────────────────────────────────────────

  Escenario: El usuario solicita 5 variantes de contraseña
    Dado que el usuario ha configurado sus parámetros de generación
    Cuando presiona el botón "Ver 5 variantes"
    Entonces la aplicación muestra una lista con 5 contraseñas diferentes
    Y cada contraseña cumple con los parámetros configurados
    Y el usuario puede hacer clic en cualquiera de ellas para copiarla

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 5: Copiar la contraseña generada
  # ─────────────────────────────────────────────────────────────

  Escenario: El usuario copia la contraseña principal al portapapeles
    Dado que el usuario ha generado una contraseña
    Cuando presiona el botón "Copiar"
    Entonces la contraseña se copia al portapapeles del sistema
    Y la aplicación muestra un mensaje de confirmación "Contraseña copiada al portapapeles"

  Escenario: El usuario copia una variante de la lista
    Dado que el usuario ha generado 5 variantes
    Cuando hace clic sobre una de las filas de la lista
    Entonces esa contraseña se copia al portapapeles
    Y la fila cambia de color brevemente como confirmación visual

  # ─────────────────────────────────────────────────────────────
  # CASO DE USO 6: Visualizar la fortaleza de la contraseña
  # ─────────────────────────────────────────────────────────────

  Escenario: La contraseña generada es evaluada como Segura
    Dado que el usuario genera una contraseña de 16 o más caracteres
    Y la contraseña contiene mayúsculas, minúsculas, números y símbolos
    Cuando la aplicación evalúa la fortaleza
    Entonces muestra la etiqueta "Segura" en color verde

  Escenario: La contraseña generada es evaluada como Media
    Dado que el usuario genera una contraseña de 12 caracteres
    Y la contraseña contiene solo letras y números sin símbolos
    Cuando la aplicación evalúa la fortaleza
    Entonces muestra la etiqueta "Media" en color amarillo

  Escenario: La contraseña generada es evaluada como Débil
    Dado que la contraseña tiene menos de 12 caracteres
    Y contiene pocos tipos de caracteres
    Cuando la aplicación evalúa la fortaleza
    Entonces muestra la etiqueta "Débil" en color rojo

# language: es
Característica: Generador de contraseñas seguras
  Como usuario que quiere proteger sus cuentas
  Quiero generar contraseñas seguras siguiendo el manual S3guR4$_
  Para que mis cuentas estén protegidas contra ataques

  Esquema del escenario: La contraseña cumple la longitud mínima requerida
    Dado que solicito una contraseña de longitud mínima <longitud>
    Cuando genero la contraseña
    Entonces la contraseña tiene al menos <longitud> caracteres

    Ejemplos:
      | longitud |
      | 12       |
      | 16       |
      | 24       |
      | 32       |

  Escenario: La contraseña aleatoria contiene mayúsculas cuando se solicitan
    Dado que el modo es aleatorio
    Y la opción de mayúsculas está activada
    Cuando genero la contraseña
    Entonces la contraseña contiene al menos una letra mayúscula

  Escenario: La contraseña aleatoria contiene números cuando se solicitan
    Dado que el modo es aleatorio
    Y la opción de números está activada
    Cuando genero la contraseña
    Entonces la contraseña contiene al menos un número

  Escenario: La contraseña aleatoria contiene símbolos cuando se solicitan
    Dado que el modo es aleatorio
    Y la opción de símbolos está activada
    Cuando genero la contraseña
    Entonces la contraseña contiene al menos un símbolo

  Escenario: Generar contraseña basada en una palabra
    Dado que el modo es basado en palabras
    Y las palabras base son "gato"
    Cuando genero la contraseña
    Entonces la contraseña tiene al menos 12 caracteres
    Y la contraseña no es igual a la palabra original "gato"

  Escenario: Generar contraseña basada en tres palabras
    Dado que el modo es basado en palabras
    Y las palabras base son "gato,perro,pez"
    Cuando genero la contraseña
    Entonces la contraseña tiene al menos 12 caracteres

  Escenario: Sin palabras ingresadas en modo palabras se genera contraseña válida
    Dado que el modo es basado en palabras
    Y no se ingresan palabras base
    Cuando genero la contraseña
    Entonces la contraseña tiene al menos 12 caracteres

  Escenario: La fortaleza de una contraseña corta con pocos tipos es débil
    Dado que tengo la contraseña "abc123"
    Cuando evalúo su fortaleza
    Entonces la fortaleza es "Débil"

  Escenario: La fortaleza de una contraseña completa es segura
    Dado que tengo la contraseña "T!g3rL!ly#2024RunS"
    Cuando evalúo su fortaleza
    Entonces la fortaleza es "Segura"

  Escenario: Dos contraseñas generadas consecutivamente son diferentes
    Dado que el modo es aleatorio
    Cuando genero la contraseña
    Y genero una segunda contraseña
    Entonces las dos contraseñas son diferentes

# Generador de Contraseñas Seguras
Proyecto Python con interfaz gráfica (tkinter) y pruebas BDD con Behave.
Basado en el Manual de Contraseñas S3guR4$_ de Hacker Mentor.

---

## Requisitos previos

- Python 3.8 o superior
- pip (viene incluido con Python)

---

## Instalación

### 1. Verificar que Python está instalado
Abre una terminal (CMD o PowerShell en Windows, Terminal en Mac/Linux) y ejecuta:
```
python --version
```
Si aparece algo como `Python 3.x.x`, continúa al paso 2.
Si no, descarga Python desde https://www.python.org/downloads/ e instálalo.

### 2. Instalar dependencias
Desde la carpeta del proyecto, ejecuta:
```
pip install behave pyperclip
```

> **Nota:** `tkinter` ya viene incluido con Python por defecto.
> Si usas Linux y falta tkinter, instálalo con:
> ```
> sudo apt install python3-tk
> ```

---

## Estructura del proyecto

```
generador_contrasenas/
├── generador.py                  # Aplicación principal (interfaz + lógica)
├── features/
│   ├── contrasenas.feature       # Escenarios de prueba en Gherkin
│   └── steps/
│       └── steps.py              # Implementación de los steps de Behave
└── README.md                     # Este archivo
```

---

## Cómo ejecutar la aplicación

Desde la carpeta raíz del proyecto:
```
python generador_contrasenas/generador.py
```

Se abrirá la ventana gráfica con dos modos:
- **Basada en palabras:** ingresa 1, 2 o 3 palabras; el programa las transforma aplicando
  sustituciones leet (a→4, e→3, o→0, s→$...), mayúsculas y relleno hasta la longitud elegida.
- **Completamente aleatoria:** genera una contraseña aleatoria garantizando al menos
  un carácter de cada tipo activado.

Puedes ajustar la longitud mínima (12–32 caracteres), activar o desactivar mayúsculas,
números y símbolos, y copiar la contraseña generada al portapapeles.

---

## Cómo ejecutar las pruebas Gherkin (Behave)

Desde la carpeta raíz del proyecto:
```
behave generador_contrasenas/features/
```

Verás en la terminal cada escenario ejecutado con su resultado (passed / failed).

Para ver más detalle:
```
behave generador_contrasenas/features/ --no-capture -v
```

---

## Criterios de fortaleza (según el manual)

| Puntos | Fortaleza |
|--------|-----------|
| 5      | Segura    |
| 3–4    | Media     |
| 1–2    | Débil     |

Los puntos se asignan por: longitud ≥ 12, longitud ≥ 16, contiene mayúsculas,
contiene números, contiene símbolos.

---

## Reglas del manual aplicadas

1. Longitud mínima de 12 caracteres
2. Combinación de mayúsculas, minúsculas, números y símbolos
3. Evita palabras sin transformar (modo palabras aplica sustituciones leet)
4. Frases secretas: el modo palabras construye frases únicas memorables
5. Las contraseñas generadas son siempre distintas (aleatoriedad)

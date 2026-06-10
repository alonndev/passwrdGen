import tkinter as tk
from tkinter import messagebox
from logica import (
    generar_aleatoria,
    generar_desde_palabras,
    evaluar_fortaleza,
)

try:
    import pyperclip
    TIENE_PYPERCLIP = True
except ImportError:
    TIENE_PYPERCLIP = False


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Generador de Contraseñas Seguras")
        self.resizable(False, False)
        self.configure(bg="#F5F4F0")
        self._build_ui()
        self._center_window()

    def _center_window(self):
        self.update_idletasks()
        w = self.winfo_width()
        h = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (w // 2)
        y = (self.winfo_screenheight() // 2) - (h // 2)
        self.geometry(f"+{x}+{y}")

    def _build_ui(self):
        BG       = "#F5F4F0"
        SURFACE  = "#FFFFFF"
        BORDER   = "#D3D1C7"
        TEXT     = "#1A1A1A"
        TEXT2    = "#555553"
        TEXT3    = "#888780"
        PURPLE   = "#7F77DD"
        PURPLE_BG   = "#EEEDFE"
        PURPLE_TEXT = "#3C3489"

        # ── Encabezado ──
        header = tk.Frame(self, bg=PURPLE_BG, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="🔐  Generador de Contraseñas Seguras",
                 font=("Segoe UI", 14, "bold"), bg=PURPLE_BG, fg=PURPLE_TEXT
                 ).pack()
        tk.Label(header, text="Basado en el Manual de Contraseñas S3guR4$_",
                 font=("Segoe UI", 9), bg=PURPLE_BG, fg="#534AB7"
                 ).pack()

        main = tk.Frame(self, bg=BG, padx=24, pady=20)
        main.pack(fill="both", expand=True)

        # ── Modo ──
        self._lbl(main, "MODO DE GENERACIÓN", TEXT3).pack(anchor="w")
        modos = tk.Frame(main, bg=BG)
        modos.pack(fill="x", pady=(4, 14))
        self.modo = tk.StringVar(value="palabras")
        rb = {"bg": BG, "fg": TEXT, "selectcolor": PURPLE_BG,
              "activebackground": BG, "font": ("Segoe UI", 10),
              "variable": self.modo, "command": self._toggle_modo}
        tk.Radiobutton(modos, text="Basada en palabras",
                       value="palabras", **rb).pack(side="left", padx=(0, 20))
        tk.Radiobutton(modos, text="Completamente aleatoria",
                       value="aleatoria", **rb).pack(side="left")

        # ── Palabras ──
        self.frame_palabras = tk.Frame(main, bg=BG)
        self.frame_palabras.pack(fill="x")
        self._lbl(self.frame_palabras, "PALABRAS BASE (1 A 3)", TEXT3).pack(anchor="w")
        pwords = tk.Frame(self.frame_palabras, bg=BG)
        pwords.pack(fill="x", pady=(4, 14))
        self.e_w1 = self._entry(pwords, "Palabra 1")
        self.e_w1.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.e_w2 = self._entry(pwords, "Palabra 2 (opcional)")
        self.e_w2.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.e_w3 = self._entry(pwords, "Palabra 3 (opcional)")
        self.e_w3.pack(side="left", fill="x", expand=True)

        # ── Longitud ──
        self._lbl(main, "LONGITUD MÍNIMA", TEXT3).pack(anchor="w")
        slider_row = tk.Frame(main, bg=BG)
        slider_row.pack(fill="x", pady=(4, 14))
        tk.Label(slider_row, text="12", font=("Segoe UI", 9),
                 bg=BG, fg=TEXT3).pack(side="left")
        self.longitud = tk.IntVar(value=16)
        tk.Scale(slider_row, from_=12, to=32, orient="horizontal",
                 variable=self.longitud, bg=BG, fg=TEXT,
                 troughcolor=BORDER, highlightthickness=0,
                 sliderrelief="flat", bd=0, showvalue=False,
                 command=self._update_len_label
                 ).pack(side="left", fill="x", expand=True, padx=8)
        tk.Label(slider_row, text="32", font=("Segoe UI", 9),
                 bg=BG, fg=TEXT3).pack(side="left")
        self.lbl_len = tk.Label(slider_row, text="16 car.",
                                font=("Segoe UI", 10, "bold"), bg=BG, fg=PURPLE)
        self.lbl_len.pack(side="left", padx=(8, 0))

        # ── Opciones ──
        self._lbl(main, "INCLUIR EN LA CONTRASEÑA", TEXT3).pack(anchor="w")
        opts = tk.Frame(main, bg=BG)
        opts.pack(fill="x", pady=(4, 14))
        cb = {"bg": BG, "fg": TEXT, "selectcolor": PURPLE_BG,
              "activebackground": BG, "font": ("Segoe UI", 10)}
        self.usar_mayus    = tk.BooleanVar(value=True)
        self.usar_nums     = tk.BooleanVar(value=True)
        self.usar_simbolos = tk.BooleanVar(value=True)
        tk.Checkbutton(opts, text="Mayúsculas (A–Z)",
                       variable=self.usar_mayus, **cb).pack(side="left", padx=(0, 16))
        tk.Checkbutton(opts, text="Números (0–9)",
                       variable=self.usar_nums, **cb).pack(side="left", padx=(0, 16))
        tk.Checkbutton(opts, text="Símbolos (!@#$...)",
                       variable=self.usar_simbolos, **cb).pack(side="left")

        # ── Botones ──
        btns = tk.Frame(main, bg=BG)
        btns.pack(fill="x", pady=(4, 20))
        tk.Button(btns, text="⟳  Generar contraseña",
                  font=("Segoe UI", 10, "bold"),
                  bg=PURPLE, fg="white", relief="flat", cursor="hand2",
                  padx=16, pady=8, command=self.generar_una
                  ).pack(side="left", padx=(0, 8))
        tk.Button(btns, text="≡  Ver 5 variantes",
                  font=("Segoe UI", 10),
                  bg=SURFACE, fg=TEXT, relief="flat", cursor="hand2",
                  bd=1, padx=16, pady=8, command=self.generar_variantes
                  ).pack(side="left")

        # ── Resultado ──
        self.frame_result = tk.Frame(main, bg=SURFACE, bd=1, relief="solid",
                                     padx=16, pady=14)
        self._lbl(self.frame_result, "CONTRASEÑA GENERADA", TEXT3).pack(anchor="w")
        self.lbl_pass = tk.Label(self.frame_result, text="",
                                 font=("Courier New", 16, "bold"),
                                 bg=SURFACE, fg=TEXT, wraplength=480, justify="left")
        self.lbl_pass.pack(anchor="w", pady=(4, 6))
        meta = tk.Frame(self.frame_result, bg=SURFACE)
        meta.pack(fill="x")
        self.lbl_badge_len = tk.Label(meta, text="", font=("Segoe UI", 9, "bold"),
                                      bg=PURPLE_BG, fg=PURPLE_TEXT, padx=8, pady=2)
        self.lbl_badge_str = tk.Label(meta, text="", font=("Segoe UI", 9, "bold"),
                                      padx=8, pady=2)
        self.lbl_badge_len.pack(side="left", padx=(0, 6))
        self.lbl_badge_str.pack(side="left")
        tk.Button(meta, text="📋 Copiar", font=("Segoe UI", 9),
                  bg=BG, fg=TEXT2, relief="flat", cursor="hand2",
                  padx=10, pady=2, command=self._copiar
                  ).pack(side="right")

        # ── Variantes ──
        self.frame_variantes = tk.Frame(main, bg=BG)
        self._lbl(self.frame_variantes, "5 VARIANTES — CLIC PARA COPIAR", TEXT3
                  ).pack(anchor="w", pady=(0, 6))
        self.lista_vars = tk.Frame(self.frame_variantes, bg=BG)
        self.lista_vars.pack(fill="x")

    # ── Helpers ──────────────────────────────────────────────────────────────

    def _lbl(self, parent, text, color):
        return tk.Label(parent, text=text, font=("Segoe UI", 8, "bold"),
                        bg=parent["bg"], fg=color)

    def _entry(self, parent, placeholder):
        e = tk.Entry(parent, font=("Segoe UI", 10), relief="solid", bd=1,
                     fg="#888780", bg="#F1EFE8")
        e.insert(0, placeholder)
        e.bind("<FocusIn>",  lambda ev, en=e, ph=placeholder: self._ph_in(ev, en, ph))
        e.bind("<FocusOut>", lambda ev, en=e, ph=placeholder: self._ph_out(ev, en, ph))
        return e

    def _ph_in(self, _, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, "end")
            entry.config(fg="#1A1A1A", bg="#FFFFFF")

    def _ph_out(self, _, entry, placeholder):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="#888780", bg="#F1EFE8")

    def _update_len_label(self, _=None):
        self.lbl_len.config(text=f"{self.longitud.get()} car.")

    def _toggle_modo(self):
        if self.modo.get() == "palabras":
            self.frame_palabras.pack(fill="x")
        else:
            self.frame_palabras.pack_forget()

    def _get_palabras(self):
        placeholders = {"Palabra 1", "Palabra 2 (opcional)", "Palabra 3 (opcional)"}
        return [e.get().strip() for e in [self.e_w1, self.e_w2, self.e_w3]
                if e.get().strip() and e.get().strip() not in placeholders]

    def _build_contrasena(self):
        lon = self.longitud.get()
        may = self.usar_mayus.get()
        num = self.usar_nums.get()
        sim = self.usar_simbolos.get()
        if self.modo.get() == "palabras":
            return generar_desde_palabras(self._get_palabras(), lon, may, num, sim)
        return generar_aleatoria(lon, may, num, sim)

    # ── Acciones ─────────────────────────────────────────────────────────────

    def generar_una(self):
        pwd = self._build_contrasena()
        etiqueta, fg, bg = evaluar_fortaleza(pwd)
        self.lbl_pass.config(text=pwd)
        self.lbl_badge_len.config(text=f"{len(pwd)} caracteres")
        self.lbl_badge_str.config(text=etiqueta, fg=fg, bg=bg)
        self.frame_result.pack(fill="x", pady=(0, 14))
        self.frame_variantes.pack_forget()
        self._pwd_actual = pwd

    def generar_variantes(self):
        self.frame_result.pack_forget()
        for w in self.lista_vars.winfo_children():
            w.destroy()
        for _ in range(5):
            pwd = self._build_contrasena()
            row = tk.Frame(self.lista_vars, bg="#FFFFFF", bd=1, relief="solid",
                           padx=12, pady=8, cursor="hand2")
            row.pack(fill="x", pady=3)
            tk.Label(row, text=pwd, font=("Courier New", 11, "bold"),
                     bg="#FFFFFF", fg="#1A1A1A", anchor="w"
                     ).pack(side="left", fill="x", expand=True)
            tk.Label(row, text=f"{len(pwd)} car.", font=("Segoe UI", 8),
                     bg="#FFFFFF", fg="#888780").pack(side="right", padx=(8, 0))
            row.bind("<Button-1>", lambda e, p=pwd, r=row: self._copiar_variante(p, r))
            for child in row.winfo_children():
                child.bind("<Button-1>", lambda e, p=pwd, r=row: self._copiar_variante(p, r))
        self.frame_variantes.pack(fill="x")

    def _copiar_variante(self, pwd, row):
        self._al_portapapeles(pwd)
        row.config(bg="#EAF3DE")
        for c in row.winfo_children():
            c.config(bg="#EAF3DE")
        self.after(800, lambda: self._reset_row(row))

    def _reset_row(self, row):
        try:
            row.config(bg="#FFFFFF")
            for c in row.winfo_children():
                c.config(bg="#FFFFFF")
        except Exception:
            pass

    def _copiar(self):
        pwd = getattr(self, "_pwd_actual", "")
        if not pwd:
            return
        self._al_portapapeles(pwd)
        messagebox.showinfo("Copiado", "Contraseña copiada al portapapeles.")

    def _al_portapapeles(self, texto):
        if TIENE_PYPERCLIP:
            pyperclip.copy(texto)
        else:
            self.clipboard_clear()
            self.clipboard_append(texto)


if __name__ == "__main__":
    app = App()
    app.mainloop()

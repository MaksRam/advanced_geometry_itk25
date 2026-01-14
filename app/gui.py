import tkinter as tk
from tkinter import ttk
from advanced_geometry_itk25.geometry_classes import SHAPES

class GeometryApp(tk.Tk):
    """Geomeetriliste kujundite GUI-rakendus."""

    def __init__(self):
        """Initsialiseerib rakenduse ja ehitab kasutajaliidese."""
        super().__init__()
        self.title("Kujundite kalkulaator (ITK25)") # Tekst tiitelribal
        self.geometry("520x420") # Akna suurus pikslites (laius x kõrgus)

        self.shape_classes = {cls.name: cls for cls in SHAPES}
        self.shape_names = list(self.shape_classes.keys())
        self.selected_shape = tk.StringVar(value=self.shape_names[0])

        # print(self.shape_classes) # {'Kuup (Cube)': <class 'geometry_classes.cube.Cube'>, 'Risttahukas (Cuboid)': <class 'geometry_classes.cuboid.Cuboid'>}
        # print(self.shape_names) # ['Kuup (Cube)', 'Risttahukas (Cuboid)']
        # print(self.selected_shape.get()) # Kuup (Cube)

        self.entries = {}

        self._build_top() # Rippmenüü
        self._build_inputs_frame() # Frame, kuhu peale tulevad label ja sisestuskast vastavalt kujundile
        self._build_buttons() # Kaks nuppu
        self._build_results() # TUlemsute kast

        self.build_inputs_for_current_shape()

    # --- UI ehitamine ---

    def _build_top(self):
        """Loob ülemise riba kujundi valiku jaoks."""
        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Vali kujund:").pack(side="left")

        self.shape_combo = ttk.Combobox(
            top,
            textvariable=self.selected_shape,
            values=self.shape_names,
            state="readonly",
            width=20,
        )
        self.shape_combo.pack(side="left", padx=10)
        # on_shape_change, kui muudetakse rippmenüüs kujundit
        self.shape_combo.bind('<<ComboboxSelected>>', self.on_shape_change)

    def _build_inputs_frame(self):
        """Loob raami kujundi sisendväljade jaoks."""
        self.inputs_frame = ttk.LabelFrame(self, text="Sisendid", padding=10)
        self.inputs_frame.pack(fill="x", padx=10, pady=(0, 10))

    def _build_buttons(self):
        """Loob Arvuta ja Puhasta nupud."""
        btns = ttk.Frame(self, padding=(10, 0))
        btns.pack(fill="x")

        # TODO command=calculate
        ttk.Button(btns, text="Arvuta", command=self.calculate
                   ).pack(side="left")
        # TODO command=clear_all
        ttk.Button(btns, text="Puhasta", command=self.clear_all).pack(side="left", padx=10)

    def _build_results(self):
        """Loob tulemuste kuvamise ala."""
        results_frame = ttk.LabelFrame(self, text="Tulemused", padding=10) # Frame
        results_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.output = tk.Text(results_frame, height=10, wrap="word") # Mitmerealine sisestuskast
        self.output.pack(fill="both", expand=True)

    # --- Kujundi vahetud ---
    def on_shape_change(self, event=None):
        """Reageerib kujundi vahetamisele rippmenüüs."""
        self.build_inputs_for_current_shape()
        self._clear_output()

    def build_inputs_for_current_shape(self):
        """Loob sisestusväljad vastavalt valitud kujundile."""
        # TODO lisa funktsionaalsus
        self._clear_inputs_frame()
        self.entries.clear()

        shape_cls = self._current_shape_class()
        for row, (key, label_text) in enumerate(shape_cls.fields):
            self._add_input_row(row, key, label_text)

            self.inputs_frame.columnconfigure(1, weight=1)
            self._focus_first_entry(shape_cls)

    def _clear_inputs_frame(self):
        """Eemaldab kõik olemasolevad sisestusväljad."""
        for child in self.inputs_frame.winfo_children():
            child.destroy()

    def _add_input_row(self, row: int, key: str, label_text: str):
        """Lisab ühe Label + Entry rea sisendite alasse."""
        ttk.Label(self.inputs_frame, text=f'{label_text}').grid(
            row=row,
            column=0,
            sticky="w",
            padx=(0,10),
            pady=4
        )

        ent = ttk.Entry(self.inputs_frame)
        ent.grid(row=row, column=1, sticky="ew", pady=4)
        self.entries[key] = ent

    def _focus_first_entry(self, shape_cls):
        """Asetab kursori esimesele sisestusväljale."""
        # TODO lisa funktsionaalsus (see on mugavus meetod)
        if not shape_cls.fields:
            return

        first_key = shape_cls.fields[0][0]
        self.entries[first_key].focus_set()



    # --- Arvutamine ---

    def calculate(self):
        """Käivitab arvutuse vastavalt sisestatud andmetele."""
        shape_cls = self._current_shape_class()
        values, errors = self._collect_inputs(shape_cls)
        self._current_shape_class()

        if errors:
            self._show_input_errors(errors)
            return

        shape, results = self._create_shape_and_results(shape_cls, values)

        if shape is None:
            return

        self._show_results(shape_cls, results)

    def _collect_inputs(self, shape_cls):
        """Loeb sisestatud väärtused ja kontrollib tühje välju."""
        values = {} # dict
        errors = [] # list

        for key, label_text in shape_cls.fields:
            raw = self._read_entry_value(key)
            if raw == '':
                errors.append(f'{label_text} on tühi')
            else:
                values[key] = raw

        return values, errors

    def _read_entry_value(self, key: str) -> str:
        """Tagastab sisestusvälja väärtuse tekstina."""
        return self.entries[key].get().strip().replace(",", ".")

    def _create_shape_and_results(self, shape_cls, values: dict):
        """Loob kujundi objekti ja arvutab tulemused."""
        try:
            shape = shape_cls(**values)
            results = shape.results()
            return shape, results
        except ValueError as error:
            self._write_line(f'Viga: {error}')
            return None, None
        except TypeError as error:
            self._write_line(f'Programmi viga (fields vs __init__): {error}')
            return None, None

    def _show_results(self, shape_cls, results: dict):
        """Kuvab arvutuste tulemused tekstikastis."""
        self._write_line(f'Kujund: {shape_cls.name}')
        self._write_line('')
        for key, value in results.items():
            self._write_kv(key, value)


    # --- Puhastamine / kuvamine ---

    def clear_all(self):
        """Puhastab kõik sisestusväljad ja tulemused."""
        self._clear_entries()
        self._clear_output()

    def _clear_entries(self):
        """Tühjendab kõik sisestusväljad."""
        for ent in self.entries.values():
            ent.delete(0, tk.END)

    def _clear_output(self):
        """Tühjendab tulemuste tekstikasti."""

        self.output.delete('1.0', tk.END)

    def _show_input_errors(self, errors):
        """Kuvab sisendvigade loendi kasutajale."""
        self._write_line('Vead sisendis')
        for error in errors:
            self._write_line(f' - {error}')

    def _write_line(self, text: str):
        """Lisab ühe rea tekstikasti."""
        self.output.insert(tk.END, text + '\n')

    def _write_kv(self, key: str, value):
        """Kuvab võtme-väärtuse paari korrektsel kujul."""
        if isinstance(value, (int, float)):
            self._write_line(f' {key}: {value:.5f}')
        else:
            self._write_line(f' {key}: {value}')

    # --- Abimeetodid ---

    def _current_shape_class(self):
        """Tagastab hetkel valitud kujundiklassi."""
        return self.shape_classes[self.selected_shape.get()]

if __name__ == "__main__":
        app = GeometryApp()
        app.mainloop()
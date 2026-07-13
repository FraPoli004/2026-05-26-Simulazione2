import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDsRating(self):
        valori = self._model.getDDvalue()
        for v in valori:
            self._view._ddrating1.options.append(ft.dropdown.Option(v))
            self._view._ddrating2.options.append(ft.dropdown.Option(v))

        self._view.update_page()

    def handleCreaGrafo(self, e):
        rmin = self._view._ddrating1.value
        rmax = self._view._ddrating2.value

        if rmin is None or rmax is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Inserire entrambe i valori dai menù a tendina", color="red"))
            self._view.update_page()
            return
        rmin = float(rmin)
        rmax = float(rmax)
        if rmax < rmin:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text(f"Inserire i valori in modo che il rating minimo sia minore di quello massimo", color="red"))
            self._view.update_page()
            return

        self._model.buildGraph_attori(rmin,rmax)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato."))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.get_numnodi()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.get_numarchi()}"))
        self._view.update_page()

    def handleCammino(self, e):
        pass


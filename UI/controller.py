import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDsRating(self): # riempi il menù a tendina
        valori = self._model.getRatings()
        for v in valori:
            self._view._ddrating1.options.append(ft.dropdown.Option(v))
            self._view._ddrating2.options.append(ft.dropdown.Option(v))
        self._view.update_page()



    def handleCreaGrafo(self, e):
        vmin = self._view._ddrating1.value
        vmax = self._view._ddrating2.value
        if vmin is None or vmax is None:  # <-- ADATTA nome dropdown; valida TUTTI gli input
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Seleziona un valore da entrambe i menù a tendina.", color="red"))
            self._view.update_page()
            return

        vmin = float(vmin)
        vmax = float(vmax)

        if vmin > vmax:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(
                ft.Text("seleziona i valori in modo che il voto minimo sia minore di quello massimo", color="red"))
            self._view.update_page()
            return


        self._model.buildGraph(vmin,vmax)

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato."))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.get_numnodi()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.get_numarchi()}"))
        self._view.txt_result.controls.append(ft.Text("ecco i 5 archi con peso maggiore:"))
        top5 =self._model.get_top5_archi()
        for a in top5:
            self._view.txt_result.controls.append(ft.Text(f"{a[0]}------->{a[1]}, peso : {a[2]}"))

        num, magg, nodi = self._model.get_componente_max()

        self._view.txt_result.controls.append(ft.Text(f"le componenti connesse presenti in questo grafo sono {num}"))
        self._view.txt_result.controls.append(ft.Text(f"la componente connessa maggiore è lunga {len(magg)} ed è composta dai seguenti nodi:"))
        for n in nodi:
            self._view.txt_result.controls.append(ft.Text(f"{n}"))


        self._view.update_page()

    def handleCammino(self, e):
        self._view.txt_result.controls.clear()
        nodi, lungh = self._model.cammino_ottimo_libero()
        if nodi is None:
            self._view.txt_result.controls.append(
                ft.Text("cammino non trovato", color="red"))

        self._view.txt_result.controls.append(ft.Text(f"cammino trovato! il cammino di lunghezza maggiore è lungo {lungh} ed è composto dai seguenti nodi:"))
        for n in nodi:
            self._view.txt_result.controls.append(ft.Text(f"{n}"))

        self._view.update_page()
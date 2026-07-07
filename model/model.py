import copy

import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._punteggio_ottimo = None
        self._cammino_ottimo = None
        self._grafo = nx.Graph()
        self._nodes = []
        self._idMap = {}


    def getRatings(self):
        return DAO.getAllRatings()

    def get_numnodi(self):
        return len(self._grafo.nodes())

    def get_numarchi(self):
        return len(self._grafo.edges())

    def buildGraph(self, vmin,vmax):  # <-- ADATTA parametri = input dell'esame
        self._grafo.clear()
        self._idMap.clear()

        # NODI
        self._nodes = DAO.getAllNodes(vmin,vmax)  # <-- ADATTA
        for n in self._nodes:
            self._grafo.add_node(n)
            self._idMap[n.id] = n

        # ARCHI
        self.addEdgesPesati(vmin,vmax)

    def addEdgesPesati(self, vmin, vmax):
        for e in DAO.getAllEdges(vmin, vmax):
            n1 = self._idMap.get(e[0])
            n2 = self._idMap.get(e[1])
            if n1 is None or n2 is None:
                continue
            self._grafo.add_edge(n1, n2, weight=e[2])

    def get_top5_archi(self):  # 5 archi di peso maggiore
        archi = []
        for u, v, data in self._grafo.edges(data=True):
            archi.append((u, v, data["weight"]))
        archi.sort(key=lambda x: x[2], reverse=True)  # decrescente per peso
        return archi[:5]

    def get_componente_max(self):  # componente più grande + suoi nodi per grado
        componenti = list(nx.connected_components(self._grafo))  # DiGraph -> nx.weakly_connected_components
        piu_grande = max(componenti, key=len)  # set di nodi
        nodi = sorted(piu_grande,
                      key=lambda n: self._grafo.degree(n), reverse=True)
        return len(componenti), piu_grande, nodi

    def cammino_ottimo_libero(self):
        self._cammino_ottimo = []
        self._punteggio_ottimo = 0  # <------- float("inf") se MINIMIZZI
        for nodo in self._grafo.nodes():
            self._calcola_cammino_ricorsivo([nodo])
        return self._cammino_ottimo, self._punteggio_ottimo

    def _calcola_cammino_ricorsivo(self, parziale):
        if len(parziale) > self._punteggio_ottimo:  # <------- < se MINIMIZZI
            self._punteggio_ottimo = len(parziale)
            self._cammino_ottimo = copy.deepcopy(parziale)  # <------- deepcopy: NON togliere
        for succ in self._calcola_successivi(parziale):
            parziale.append(succ)
            self._calcola_cammino_ricorsivo(parziale)
            parziale.pop()

    def _calcola_successivi(self, parziale):  # <------- CALCOLA SUCCESSIVI
        ultimo = parziale[-1]
        ammissibili = []
        for s in self._grafo.neighbors(ultimo):  # <------- neighbors(ultimo) se NON orientato
            if s in parziale:
                continue
            ok_nodo = s.dataNascita > ultimo.dataNascita  # <------- FILTRO SUI NODI ( > cresc / < decr )
            if ok_nodo:  # <------- tieni in AND SOLO i filtri richiesti
                ammissibili.append(s)
        return ammissibili

    def _calcola_score(self, cammino):  # <------- SCORE (cambia la formula)
        score = 0
        for i in range(len(cammino) - 1):
            score += self._grafo[cammino[i]][cammino[i + 1]]["weight"]
        return score

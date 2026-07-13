import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._grafo = nx.Graph()  # <-- nx.DiGraph() se ORIENTATO
        self._nodes = []
        self._idMap = {}
        self._valori = {}  # dizionario-attributo per il peso (se serve)

        # ---- getter / pass-through ----------------------------------------------

    def grafo(self):
        return self._grafo

    def getNodes(self):
        return self._grafo.nodes()

    def getDDvalue(self):
        return DAO.getDDvalue()

    def get_numnodi(self):
        return len(self._grafo.nodes())

    def get_numarchi(self):
        return len(self._grafo.edges())

    def buildGraph_attori(self,rmin,rmax):
        self._grafo.clear()
        self._idMap.clear()
        self._nodes = DAO.getAllNodes_attori(rmin,rmax)
        for n in self._nodes:
            self._grafo.add_node(n)
            self._idMap[n.id] = n
        self.addEdges_attori(rmin,rmax)

    def addEdges_attori(self,rmin,rmax):
        for e in DAO.getEdges_attori(rmin,rmax):  # e = (id1, id2, peso)
            n1 = self._idMap.get(e[0])
            n2 = self._idMap.get(e[1])
            if n1 is not None and n2 is not None:
                self._grafo.add_edge(n1, n2, weight=e[2])
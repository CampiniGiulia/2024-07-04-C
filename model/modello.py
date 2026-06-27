import copy

from database.DAO import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._idMap = {}

    def getYears(self):
        return DAO.get_all_years()

    def getShapes(self, anno):
        return DAO.get_all_forme(anno)

    def buildGraph(self, forma, anno):
        self._graph.clear()
        self._nodes = DAO.get_all_nodi(anno, forma)
        self._graph.add_nodes_from(self._nodes)
        for node in self._nodes:
            self._idMap[node.id] = node
        archi = DAO.get_all_archi(anno, forma)
        for a in archi:
            u = self._idMap[a[0]]
            v = self._idMap[a[1]]
            peso = a[2]
            self._graph.add_edge(u,v, weight=peso)

    def getDetails(self):
        return len(self._graph.nodes), len(self._graph.edges)

    def getTop5Archi(self):
        archi = list(self._graph.edges(data=True))
        archi.sort(key=lambda x: x[2]['weight'], reverse=True)
        return archi[:5]


    def getBestPath(self):
        self._bestSoluzione = []
        self._bestScore = 0
        parziale = []
        self._avvistamenti = dict.fromkeys(range(0,13), 0)
        for n in self._graph.nodes():
            self._avvistamenti[n.datetime.month] += 1
            parziale.append(n)
            self._ricorsione(parziale)
            parziale.pop()
            self._avvistamenti[n.datetime.month] -= 1
        return self._bestSoluzione, self._bestScore

    def _ricorsione(self, parziale):
        #condizione ottimale
        if self._score(parziale) > self._bestScore:
            self._bestSoluzione = copy.deepcopy(parziale)
            self._bestScore= self._score(parziale)
        #cond. ricorsiva
        for n in self._graph.successors(parziale[-1]):
            if n not in parziale and n.duration > parziale[-1].duration and self._avvistamenti[n.datetime.month] < 2:
                self._avvistamenti[n.datetime.month] += 1
                parziale.append(n)
                self._ricorsione(parziale)
                parziale.pop()
                self._avvistamenti[n.datetime.month] -= 1

    def _score(self, parziale):
        tot = 0
        tot += 100 * len(parziale)
        if len(parziale) == 1:
            return tot
        for n in range(1, len(parziale)-1):
            if parziale[n].datetime.month == parziale[n+1].datetime.month:
                tot+= 200
        return tot

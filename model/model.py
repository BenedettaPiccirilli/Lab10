from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi)
        presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        # TODO
        self.G.clear()
        self._nodes = DAO.get_all_filiali()
        id_map= {f.id: f for f in self._nodes}
        self.G.add_nodes_from(self._nodes)

        coppie={}
        for orig_id, dest_id, importo in DAO.get_all_bonifici():
            if orig_id is None or dest_id is None or orig_id == dest_id:
                continue
            chiave=(min(orig_id, dest_id), max(orig_id, dest_id))
            coppie.setdefault(chiave, []).append(float(importo))

        for (f1_id, f2_id), importi in coppie.items():
            importo_medio =sum(importi)/len(importi)
            if importo_medio >= threshold:
                f1= id_map.get(f1_id)
                f2= id_map.get(f2_id)
                if f1 is not None and f2 is not None:
                    self.G.add_edge(f1, f2, weight=importo_medio)
        self._edges = list(self.G.edges(data=True))

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i
        corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return list(self.G.edges(data=True))

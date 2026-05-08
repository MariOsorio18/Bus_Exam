class Nodo:
    def __init__(self, datos, padre=None):
        self.datos = datos
        self.padre = padre
        self.hijos = []
        self.costo = 0

    def get_datos(self):
        return self.datos

    def get_padre(self):
        return self.padre

    def set_hijos(self, hijos):
        self.hijos = hijos
        for hijo in self.hijos:
            hijo.padre = self

    def get_hijos(self):
        return self.hijos

    def set_costo(self, costo):
        self.costo = costo

    def get_costo(self):
        return self.costo

    def igual(self, nodo):
        return self.datos == nodo.get_datos()

    def en_lista(self, lista_nodos):
        for nodo in lista_nodos:
            if self.igual(nodo):
                return True
        return False
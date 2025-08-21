from nuclear.materials import Material,Fuel,Waste,Auxiliary
from typing import Tuple, List, Optional, Set
from nuclear.errors import ReactorException

class ReactorSimulator:
    def __init__(self):
        self._materials = {}

    # R1
    def add_fuel(self, name: str, energy: float, price: int) -> None:
        self._materials[name] = Fuel(name,energy,price)

    def add_waste(self, name: str, energy: float, disposal_cost: int) -> None:
        self._materials[name] = Waste(name,energy,disposal_cost)

    def add_auxiliary(self, name: str) -> None:
       self._materials[name] = Auxiliary(name)

    def get_material(self, name) -> Material:
        return self._materials[name]

    # R3
    def add_intermediate(self, product: str, intermediate: str, quantities: Tuple[float, float]) -> None:
        prodotto = self._materials[product]
        intermezzo = self._materials[intermediate]

        for material in self._materials.values(): #ciclo su tutti i materiali senza le chiavi uso .values()
            for product in material.products: #per ogni materiale ciclo sui prodotti che sono tuple (material,quantita)
                if prodotto == product[0]: #se il prodotto corrente è uguale a quello che vogliamo sostituire
                    material.products.remove(product) #rimuovo il collegamento
                    material.add_product(intermezzo,quantities[0]) #aggiungo come nuovo prodotto l'intermezzo con la sua quantita specificato dalla tupla
        intermezzo.add_product(prodotto,quantities[1]) #prodotto finale con la seconda quantita


    # R4

    def find_inconsistency(self, fuel: str, auxiliary: Set[str]) -> Optional[str]:
        fuel = self._materials[fuel]
        materials = [fuel] #lista di fuel che contiene materiali da controllare
        inconsistency = None #variabile che tiene traccia dell'evetuanel ausiliario mancante
        while materials and not inconsistency: #finche abbiamo materiale e non abbiamo trovato inconsistency
            mat = materials.pop() #prendiamo ultimo materiale dalla lista
            if mat.products: #controllo se il materiale ha prodotti
                if mat.auxiliary is not None and mat.auxiliary.name not in auxiliary:
                    inconsistency = mat.auxiliary.name
                    #se il materiale corrente richiese ausilio (mat.auxiliary non è none) 
                    #e nome dell'ausiliario non è presente nel set auxiliary
                    #allora c'è un problema, assegniamo nome dell'ausiliario a inconsisitency
                else:
                    for mat, _ in mat.products:
                        materials.append(mat)
        return inconsistency

    # R5
    def simulate_reaction(self, fuel, quantity) -> Tuple[List[Tuple[str, float]], float, float]:
        pass


    @staticmethod
    def recursive_sim(material, quantity, unused):
        pass
'''
        path = []
        visited = set()
        if self._materials[fuel].auxiliary.name not in auxiliary:
            return self._materials[fuel].auxiliary.name
        path.append(self._materials[fuel])
        visited.add(self._materials[fuel])
        for vicino in self._materials[fuel].products:
            if vicino[0] not in visited:
                if self.find_inconsistency(vicino[0], auxiliary):
                    return vicino[0].auxiliary.name
        path.pop()
        return None
        
'''
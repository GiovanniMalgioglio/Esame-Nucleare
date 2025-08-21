from nuclear.materials import Material, Fuel, Waste, Auxiliary
from typing import Tuple, List, Optional, Set
from nuclear.errors import ReactorException

class ReactorSimulator:
    def __init__(self):
        self._materials = {}

    # R1
    def add_fuel(self, name: str, energy: float, price: int) -> None:
        self._materials[name] = Fuel(name, energy, price)

    def add_waste(self, name: str, energy: float, disposal_cost: int) -> None:
        self._materials[name] = Waste(name, energy, disposal_cost)

    def add_auxiliary(self, name: str) -> None:
        self._materials[name] = Auxiliary(name)

    def get_material(self, name) -> Material:
        return self._materials[name]

    # R3
    def add_intermediate(self, product: str, intermediate: str, quantities: Tuple[float, float]) -> None:
        pr = self._materials[product]
        inter = self._materials[intermediate]
        for material in self._materials.values():
            for product in material.products:
                if pr == product[0]:
                    material.products.remove(product)
                    material.add_product(inter, quantities[0])
        inter.add_product(pr, quantities[1])

    # R4
    '''
    def _depth_first(self, current:int, end:int, path:list[int], visited:set[int]) -> bool:
        path.append(current) #aggiungo current al path, che al primo giro coincide con lo start
        visited.add(current) #aggiungo che ho visitato quel nodo
        if current == end: #se il current coincide con la fine bon, son arrivato
            return True   #ho trovato il percorso
        for vicino in self._adj[current]: #se no vado a vedere i vicini
            if vicino not in visited: #controllo quelli che non ho già controllato
                if self._depth_first(vicino, end, path, visited): #eseguo nuovamente sui vicini
                    return True   #se da quella strada ho trovato il percorso propago il true
        path.pop() #se nessuno dei vicini ha funzionato, tolgo il nodo dal path (ultimo aggiunto) e mi dico che quella strada non ha funzionato (backtracking)
        return False #questa strada non va
    '''
    def _dfs(self, material: Material, auxiliary: Set[str], visited: Set[Material]) -> Optional[str]:
        if material in visited:
            return None #se l'ho già visitato ignora
        visited.add(material)

        # Controlla se ha un auxiliary non ammesso
        if material.auxiliary and material.auxiliary.name not in auxiliary:
            return material.auxiliary.name

        for product in material.products: #continuo ricerca su tutti
            res = self._dfs(product[0], auxiliary, visited)
            if res:
                return res #se trovo propago
        return None #se tutto ok

    def find_inconsistency(self, fuel: str, auxiliary: Set[str]) -> Optional[str]:
        visited = set()
        return self._dfs(self._materials[fuel], auxiliary, visited)




    # R5
    def simulate_reaction(self, fuel, quantity) -> Tuple[List[Tuple[str, float]], float, float]:
        unused = []
        fuel_material = self.get_material(fuel)
        energy, disposal = self.recursive_sim(fuel_material, quantity, unused)
        return unused, energy, disposal


    @staticmethod
    def recursive_sim(material, quantity, unused):
        energy = 0
        disposal = 0

        # Caso base: il materiale non ha prodotti → è una scoria
        if not material.products:
            unused.append((material.name, quantity))
            disposal = material.disposal_cost * quantity
        else:
            # Ricorsione sui prodotti
            for submaterial, qta in material.products:
                sub_energy, sub_disposal = ReactorSimulator.recursive_sim(submaterial, qta * quantity, unused)
                energy += sub_energy
                disposal += sub_disposal

            # Energia del materiale attuale
            energy += material.energy * quantity

        return energy, disposal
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
from abc import ABC, abstractmethod
from typing import List, Tuple, Optional
from nuclear.errors import ReactorException


class Material(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @property
    @abstractmethod
    def energy(self) -> float:
        pass

    @property
    @abstractmethod
    def info(self) -> str:
        pass

    @property
    @abstractmethod
    def auxiliary(self) -> Optional["Material"]:
        pass

    @abstractmethod
    def set_auxiliary(self, material: "Material") -> None:
        pass

    @abstractmethod
    def add_product(self, product: "Material", quantity: float) -> None:
        pass

    @property
    @abstractmethod
    def products(self) -> List[Tuple["Material", float]]:
        pass

class Fuel(Material):
    def __init__(self,name,energy,price):
        self._name = name
        self._energy = energy
        self._price = price
        self._auxiliary = None
        self._products = []

    @property
    def name(self):
        return self._name
    @property
    def energy(self):
        return self._energy    
    @property
    def info(self):
        return f"Price {self._price}"
    
    @property
    def auxiliary(self):
        return self._auxiliary
    
    def set_auxiliary(self, material):
        self._auxiliary = material
        

    def add_product(self, product, quantity):
        self._products.append((product,quantity))

    @property
    def products(self):
        return self._products
    
class Waste(Material):
    def __init__(self,name,energy,disposal_cost):
        self._name = name
        self._energy = energy
        self._disposal_cost = disposal_cost
        self._products = []
        self._auxiliary = None

    @property
    def name(self):
        return self._name
    @property
    def energy(self):
        return self._energy
    @property
    def disposal_cost(self):
        return self._disposal_cost
    
    @property
    def info(self):
        return f"Disposal {self._disposal_cost}"
    
     
    @property
    def auxiliary(self):
        return self._auxiliary
    
    def set_auxiliary(self, material):
        self._auxiliary = material
    def add_product(self, product, quantity):
        self._products.append((product,quantity))
    @property
    def products(self):
        return self._products

class Auxiliary(Material):
    def __init__(self,name):
        self._name = name

    @property
    def name(self):
        return self._name
    @property
    def energy(self):
        return 0
    @property
    def info(self):
        return ""
            
     
    @property
    def auxiliary(self):
        None
    
    def set_auxiliary(self, material):
        raise ReactorException
    def add_product(self, product, quantity):
        raise ReactorException
    @property
    def products(self):
        return []

       
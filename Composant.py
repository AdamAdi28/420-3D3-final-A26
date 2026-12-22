from abc import ABC, abstractmethod

class ComposantVentes(ABC):
    @abstractmethod
    def ventes_totales(self) -> float:
        pass

    @abstractmethod
    def nombre_transactions(self) -> int:
        pass
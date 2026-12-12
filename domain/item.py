from abc import ABC, abstractmethod

class Item(ABC):

    @abstractmethod
    def apply(self, Character) -> str:
        """Apply this items effect to a character, return a string"""
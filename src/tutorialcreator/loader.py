from abc import abstractmethod, ABC

class Loader(ABC):

    @abstractmethod
    def compute(self, params : dict) -> dict:
        pass



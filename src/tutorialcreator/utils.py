import yaml
from jinja2 import Undefined

def load_params(path : str) -> dict:
    with open(path, 'r') as fp:
        return yaml.safe_load(fp)

class PlaceHolderUndefined(Undefined):
    def __str__(self):

        if self._undefined_name:
            return self._undefined_name
        return super().__str__()

    __repr__ = __str__


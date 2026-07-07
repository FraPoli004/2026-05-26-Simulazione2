from dataclasses import dataclass, field
from datetime import date


@dataclass
class Nodo:
    id: int
    name: str
    dataNascita: date

    def __hash__(self):
        return hash(self.id)                       # hash sulla SOLA chiave identificativa

    def __eq__(self, other):
        return isinstance(other, Nodo) and self.id == other.id

    def __str__(self):
        return f"{self.name}"                       # come appare in stampe e dropdown
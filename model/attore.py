from dataclasses import dataclass, field
from datetime import date


@dataclass
class Attore:                                  # riga di 'names' (12611 nodi)
    id: str
    name: str
    height: int
    date_of_birth: date
    known_for_movies: str                      # stringa grezza 'tt1,tt2' (spesso NULL)
    known_for_list: list = field(default_factory=list)   # riempito nel DAO
    known_for_dict: dict = field(default_factory=dict)   # riempito nel DAO
    def __hash__(self): return hash(self.id)
    def __eq__(self, o): return isinstance(o, Attore) and self.id == o.id
    def __str__(self): return f"id:{self.id}, name: {self.name}, height: {self.height}, date_of_birth: {self.date_of_birth}"
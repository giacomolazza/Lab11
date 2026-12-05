from dataclasses import dataclass

@dataclass
class Stazione:
    id: int
    nome: str
    localita: str
    altitudine: float
    binari: int
    attiva: int

    def __str__(self) -> str:
        return f"{self.nome}({self.localita})"

    def __hash__(self) -> int:
        return hash(self.id)

    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id
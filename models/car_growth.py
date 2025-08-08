from dataclasses import dataclass
from decimal import Decimal

@dataclass
class CarGrowth:
    id: int
    state: str
    year_from: int
    year_to: int
    increased_cars_amount: int
    growth_percentage: float

    @staticmethod
    def from_row(row: dict) -> "CarGrowth":
        gp = row["growth_percentage"]
        if isinstance(gp, Decimal):
            gp = float(gp)
        return CarGrowth(
            id=row["id"],
            state=row["state"],
            year_from=row["year_from"],
            year_to=row["year_to"],
            increased_cars_amount=row["increased_cars_amount"],
            growth_percentage=gp,
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "state": self.state,
            "year_from": self.year_from,
            "year_to": self.year_to,
            "increased_cars_amount": self.increased_cars_amount,
            "growth_percentage": self.growth_percentage,
        }

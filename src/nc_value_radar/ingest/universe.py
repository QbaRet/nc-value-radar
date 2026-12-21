from dataclasses import dataclass
from typing import Literal

Market = Literal["GPW", "NC"]


@dataclass(frozen=True)
class Company:
    ticker: str
    name: str
    market: Market


SEED_UNIVERSE: tuple[Company, ...] = (
    Company("ACT", "Action", "GPW"),
    Company("COG", "Cognor Holding", "GPW"),
    Company("EUR", "Eurocash", "GPW"),
    Company("GNS", "Niewiadów Polska Grupa Militarna", "GPW"),
    Company("RVU", "Ryvu Therapeutics", "GPW"),
    Company("TOR", "Torpol", "GPW"),
    Company("ELT", "Elektrotim", "GPW"),
    Company("1AT", "Atal", "GPW"),
    Company("APT", "Apator", "GPW"),
    Company("LFR", "Liftero", "NC"),
    Company("PGH", "Polska Grupa Hutnicza", "NC"),
    Company("ICG", "Ice Code Games", "NC"),
)


def get_universe() -> list[Company]:
    return list(SEED_UNIVERSE)

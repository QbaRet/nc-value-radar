from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    min_daily_turnover_pln: float = 50_000.0

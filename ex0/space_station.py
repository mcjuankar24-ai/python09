"""Módulo para la validación de datos de estaciones espaciales."""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    """Modelo de Pydantic que representa una estación espacial."""

    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    """Función de demostración para validaciones válidas e inválidas."""
    print("Space Station Data Validation")
    print("-" * 30)

    # 1. Intento de creación de una estación válida
    try:
        valid_station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2026-07-07T12:00:00",  # Conversión automática
            is_operational=True,
            notes="Routine patrol active.",
        )
        print("Valid station created:")
        print(f"ID: {valid_station.station_id}")
        print(f"Name: {valid_station.name}")
        print(f"Crew: {valid_station.crew_size} people")
        print(f"Power: {valid_station.power_level}%")
        print(f"Oxygen: {valid_station.oxygen_level}%")
        print(f"Status: {'Operational' if valid_station.is_operational else
                         'Down'}")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "-" * 30)

    # 2. Intento de creación de una estación inválida (crew_size > 20)
    try:
        print("Attempting to create invalid station (crew_size = 25)...")
        SpaceStation(
            station_id="ISS002",
            name="Overcrowded Station",
            crew_size=25,  # Inválido (> 20)
            power_level=50.0,
            oxygen_level=50.0,
            last_maintenance=datetime.now(),
        )
    except ValidationError as e:
        print("Expected validation error:")
        # Extraemos solo el mensaje del error específico para limpiar el output
        for error in e.errors():
            print(f"{error['loc'][0]}: {error['msg']}")


if __name__ == "__main__":
    main()

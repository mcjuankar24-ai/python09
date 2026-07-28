from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):

    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("-" * 30)
    try:
        v_stat = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance=datetime.fromisoformat("2026-07-25T12:00:00"),
            is_operational=True,
            notes="Routine patrol active.",
        )
        print("Valid station created:")
        print(f"ID: {v_stat.station_id}")
        print(f"Name: {v_stat.name}")
        print(f"Crew: {v_stat.crew_size} people")
        print(f"Power: {v_stat.power_level}%")
        print(f"Oxygen: {v_stat.oxygen_level}%")
        print(f"Status: {'Operational' if v_stat.is_operational else 'Down'}")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "-" * 30)
    try:
        print("Attempting to create invalid station (crew_size = 25)...")
        SpaceStation(
            station_id="ISS002",
            name="Overcrowded Station",
            crew_size=25,
            power_level=50.0,
            oxygen_level=50.0,
            last_maintenance=datetime.now(),
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(f"{error['loc'][0]}: {error['msg']}")


if __name__ == "__main__":
    main()

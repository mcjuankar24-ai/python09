"""Módulo para gestionar y validar misiones espaciales y su tripulación."""

from datetime import datetime
from enum import Enum
from typing import List
from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    """Rangos de la tripulación."""

    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    """Modelo que representa un miembro individual de la tripulación."""

    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=2, max_length=50)
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    """Modelo que representa una misión espacial con múltiples tripulantes."""

    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(..., ge=1, le=3650)
    crew: List[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode="after")
    def validate_mission_safety(self) -> "SpaceMission":
        """Valida que la tripulación y misión cumplan las medidas de seguridad."""
        # 1. Mission ID debe comenzar con 'M'
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        # 2. Toda la tripulación de la lista debe estar activa
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")

        # 3. Debe haber al menos un rango superior (Commander o Captain) al mando
        has_leader = any(
            member.rank in (Rank.COMMANDER, Rank.CAPTAIN) for member in self.crew
        )
        if not has_leader:
            raise ValueError("Mission must have at least one Commander or Captain")

        # 4. Misiones largas (> 365 días) exigen un 50% o más de personal experimentado (5+ años)
        if self.duration_days > 365:
            experienced_count = sum(
                1 for member in self.crew if member.years_experience >= 5
            )
            if (experienced_count / len(self.crew)) < 0.5:
                raise ValueError(
                    "Long missions (> 365 days) need 50% experienced crew (5+ years)"
                )

        return self


def main() -> None:
    """Demostración de validación de misiones espaciales complejas."""
    print("Space Mission Crew Validation")
    print("-" * 30)

    # Creación de tripulantes de prueba
    leader = CrewMember(
        member_id="C001",
        name="Sarah Connor",
        rank=Rank.COMMANDER,
        age=45,
        specialization="Mission Command",
        years_experience=15,
    )
    officer_1 = CrewMember(
        member_id="O002",
        name="John Smith",
        rank=Rank.LIEUTENANT,
        age=32,
        specialization="Navigation",
        years_experience=6,
    )
    officer_2 = CrewMember(
        member_id="O003",
        name="Alice Johnson",
        rank=Rank.OFFICER,
        age=28,
        specialization="Engineering",
        years_experience=3,
    )

    # 1. Misión Válida
    try:
        valid_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2026-12-01T08:00:00",
            duration_days=900,  # Larga, requiere >= 50% exp. Aquí 2 de 3 tienen >= 5 años (66%) -> OK
            crew=[leader, officer_1, officer_2],
            budget_millions=2500.0,
        )
        print("Valid mission created:")
        print(f"Mission: {valid_mission.mission_name}")
        print(f"ID: {valid_mission.mission_id}")
        print(f"Destination: {valid_mission.destination}")
        print(f"Duration: {valid_mission.duration_days} days")
        print(f"Budget: ${valid_mission.budget_millions}M")
        print(f"Crew size: {len(valid_mission.crew)}")
        print("Crew members:")
        for m in valid_mission.crew:
            print(f"  {m.name} ({m.rank.value}) - {m.specialization}")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "-" * 30)

    # 2. Misión Inválida (Sin líder con rango Commander o Captain)
    try:
        print("Attempting to create a mission without a Commander or Captain...")
        SpaceMission(
            mission_id="M2024_MOON",
            mission_name="Lunar Mining Trip",
            destination="Moon",
            launch_date=datetime.now(),
            duration_days=30,
            crew=[officer_1, officer_2],  # Ninguno es Captain o Commander
            budget_millions=150.0,
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(f"{error['msg']}")


if __name__ == "__main__":
    main()

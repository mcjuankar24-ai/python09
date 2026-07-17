"""Módulo para el registro y validación de contactos alienígenas."""

from datetime import datetime
from enum import Enum
from typing import Optional
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    """Tipos permitidos de contacto alienígena."""

    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    """Modelo que representa un reporte de contacto alienígena."""

    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(..., min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_business_rules(self) -> "AlienContact":
        """Valida las reglas lógicas complejas del reporte
        tras el tipado básico."""
        # 1. Contact ID debe empezar por "AC"
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        # 2. Contactos físicos deben estar verificados obligatoriamente
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        # 3. El contacto telepático requiere un mínimo de 3 testigos
        if self.contact_type == ContactType.TELEPATHIC and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at"
                             " least 3 witnesses")

        # 4. Señales fuertes (> 7.0) deben incluir el mensaje recibido
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError("Strong signals (>7.0) should include "
                             "received messages")

        return self


def main() -> None:
    """Demostración de flujos correctos y erróneos de logs de contacto."""
    print("Alien Contact Log Validation")
    print("-" * 30)

    # 1. Contacto Válido
    try:
        valid_contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp="2026-07-07T21:00:00",
            location="Area 51, Nevada",
            contact_type=ContactType.RADIO,
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            message_received="Greetings from Zeta Reticuli",
            is_verified=False,
        )
        print("Valid contact report:")
        print(f"ID: {valid_contact.contact_id}")
        print(f"Type: {valid_contact.contact_type.value}")
        print(f"Location: {valid_contact.location}")
        print(f"Signal: {valid_contact.signal_strength}/10")
        print(f"Duration: {valid_contact.duration_minutes} minutes")
        print(f"Witnesses: {valid_contact.witness_count}")
        print(f"Message: '{valid_contact.message_received}'")
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("\n" + "-" * 30)

    # 2. Contacto Inválido (Telepático con menos de 3 testigos)
    try:
        print("Attempting to create invalid telepathic contact"
              " (witness_count = 1)...")
        AlienContact(
            contact_id="AC_TELE_999",
            timestamp=datetime.now(),
            location="Unknown Sector",
            contact_type=ContactType.TELEPATHIC,
            signal_strength=4.0,
            duration_minutes=10,
            witness_count=1,  # Rompe la regla (requiere >= 3)
            is_verified=True,
        )
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(f"{error['msg']}")


if __name__ == "__main__":
    main()

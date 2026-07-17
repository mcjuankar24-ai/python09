<p align="center">
  <img src="https://img.shields.io/badge/Language-Python%203.10%2B-blue?style=for-the-badge&logo=python" alt="Python Version">
  <img src="https://img.shields.io/badge/Topic-Pydantic%20Validation-red?style=for-the-badge" alt="Pydantic">
  <img src="https://img.shields.io/badge/Linter-Flake8-green?style=for-the-badge" alt="Flake8 Standard">
  <img src="https://img.shields.io/badge/Type%20Checking-Mypy-orange?style=for-the-badge" alt="Mypy Checked">
</p>

# Cosmic Data — Discover Pydantic Models & Validation

**42 [Your Campus]** | **Author:** [your-intra]
**Version:** 3.0

## 📖 Summary

Welcome to the Cosmic Data Observatory. This project is the survival toolkit
for validating messy, real-world-shaped data with **Pydantic 2.x**: basic
models with `BaseModel`/`Field`, custom business-rule validation with
`@model_validator(mode='after')`, and nested models with list relationships.

Each exercise is an independent mission themed around space data: station
telemetry, alien contact reports, and mission crew management.

## 🛠 Requirements

- Python 3.10+
- Code respects `flake8` linter standards
- All code includes comprehensive type annotations (checked with `mypy`)
- Exception handling protects the data streams from corruption
- All standard classes, collections, and built-in functions are authorized
- Must use **Virtual environments** (recommended: `venv`, `virtualenv`, or `conda`)
- Must use **Pydantic 2.x** for every exercise, installed via `pip`
- Deprecated Pydantic v1 decorators (`@validator`) are not used —
  `@model_validator(mode='after')` is used instead

## 📂 Project Structure

```
.
├── ex0/
│   └── space_station.py   # Exercise 0: Space Station Data
├── ex1/
│   └── alien_contact.py   # Exercise 1: Alien Contact Logs
├── ex2/
│   └── space_crew.py      # Exercise 2: Space Crew Management
└── README.md
```

## 🌱 Exercises

### Exercise 0 — Space Station Data (`space_station.py`)
Basic Pydantic model fundamentals. The `SpaceStation` model validates
`station_id` (3-10 chars), `name` (1-50 chars), `crew_size` (1-20),
`power_level` and `oxygen_level` (0.0-100.0%), `last_maintenance`
(datetime, with automatic string-to-datetime conversion), `is_operational`
(defaults to `True`), and an optional `notes` field (max 200 chars).
`main()` demonstrates a valid station and a validation failure
(`crew_size` above the allowed maximum).

### Exercise 1 — Alien Contact Logs (`alien_contact.py`)
Custom validation rules built on top of a `ContactType` enum
(`radio`, `visual`, `physical`, `telepathic`). Field-level constraints
cover `contact_id`, `timestamp`, `location`, `signal_strength`,
`duration_minutes`, `witness_count`, `message_received`, and
`is_verified`. A `@model_validator(mode='after')` enforces four business
rules: contact IDs must start with `"AC"`, physical contacts must be
verified, telepathic contacts require 3+ witnesses, and strong signals
(> 7.0) should include a received message.

### Exercise 2 — Space Crew Management (`space_crew.py`)
Nested models and complex relationships. `CrewMember` (with a `Rank`
enum: `cadet`, `officer`, `lieutenant`, `captain`, `commander`) is
embedded as a `List[CrewMember]` inside `SpaceMission`. A
`@model_validator(mode='after')` on `SpaceMission` enforces mission
safety rules: mission IDs must start with `"M"`, all crew must be active,
at least one Commander or Captain must be present, and missions longer
than 365 days require at least 50% of the crew to have 5+ years of
experience.

## ▶️ Usage

```bash
# Exercise 0
python3 ex0/space_station.py

# Exercise 1
python3 ex1/alien_contact.py

# Exercise 2
python3 ex2/space_crew.py
```

## ✅ Checks

```bash
flake8 .
mypy .
```

## 🤖 AI Usage Notice

In line with the project's AI Instructions chapter, any AI-assisted code in
this repository was reviewed, tested, and fully understood before
submission. AI was used to reduce repetitive tasks and support learning,
not to replace understanding of the underlying concepts: Pydantic model
definition, field-level validation, custom business-rule validation with
`model_validator`, and nested model relationships.

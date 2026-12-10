"""tfm-sjekk — validerer TFM-merking i IFC-modeller.

Se `specification/tfm-sjekk-spesifikasjon.md` for hele spesifikasjonen.
Paragrafhenvisninger i koden (§4, §8, …) peker dit.
"""

from importlib.metadata import PackageNotFoundError, version

from tfm_sjekk.kontekst import Kontekst
from tfm_sjekk.modell import Alvorlighet, Funn, IfcObjekt, TfmId
from tfm_sjekk.parser import ParseFeil, parse

# Leses av pakken, ikke skrevet her. Her sto det «0.1.0» fram til 1.0 — en
# streng i koden driver fra pyproject.toml ved første bump, og ingenting sier fra.
try:
    __version__ = version("tfm-sjekk")
except PackageNotFoundError:  # kjørt fra en kildemappe uten installasjon
    __version__ = "ukjent"

__all__ = [
    "Alvorlighet",
    "Funn",
    "IfcObjekt",
    "Kontekst",
    "ParseFeil",
    "TfmId",
    "parse",
]

"""
Kosten schätzen und mitzählen
-----------------------------
Die Claude API rechnet nach "Tokens" ab (grob: ein Token ≈ 3-4 Zeichen Text).
Eingabe (was wir schicken) und Ausgabe (was Claude schreibt) kosten unterschiedlich viel.

Preise für Claude Opus 5.5 (Stand Dezember 2026, in US-Dollar pro 1 Mio. Tokens).
Vor dem ersten echten Lauf auf der Preisseite von Anthropic prüfen.
"""

PREIS_EINGABE = 4.00    # $ pro 1 Mio. Eingabe-Tokens
PREIS_AUSGABE = 20.00   # $ pro 1 Mio. Ausgabe-Tokens

ZEICHEN_PRO_TOKEN = 3.0          # vorsichtig gerechnet (deutsche Texte, Zahlen, Tabellen)
AUSGABE_TOKENS_JE_ANFRAGE = 4000  # Annahme inkl. "Nachdenken" der KI, eher großzügig
PROMPT_ZUSCHLAG = 800             # Tokens für Anweisungen und Prüfpunkte je Anfrage


def dollar(eingabe_tokens: int, ausgabe_tokens: int) -> float:
    return eingabe_tokens / 1_000_000 * PREIS_EINGABE + ausgabe_tokens / 1_000_000 * PREIS_AUSGABE


def betrag(dollar_wert: float) -> str:
    return f"{dollar_wert:.2f} $".replace(".", ",")


def tausender(zahl: int) -> str:
    return f"{zahl:,}".replace(",", ".")


def schaetzen(seitentexte_je_anfrage: list[str]) -> tuple[int, int, float]:
    """Schätzt Tokens und Kosten, bevor etwas an die API geht.
    seitentexte_je_anfrage: pro geplanter Anfrage der gesamte Text, der mitgeschickt wird."""
    eingabe = sum(int(len(t) / ZEICHEN_PRO_TOKEN) + PROMPT_ZUSCHLAG for t in seitentexte_je_anfrage)
    ausgabe = AUSGABE_TOKENS_JE_ANFRAGE * len(seitentexte_je_anfrage)
    return eingabe, ausgabe, dollar(eingabe, ausgabe)


class Zaehler:
    """Zählt während eines echten Laufs die tatsächlich verbrauchten Tokens."""

    def __init__(self):
        self.eingabe = 0
        self.ausgabe = 0

    def hinzufuegen(self, eingabe: int, ausgabe: int) -> None:
        self.eingabe += eingabe
        self.ausgabe += ausgabe

    def kosten(self) -> float:
        return dollar(self.eingabe, self.ausgabe)

import re

from num2words import num2words

from odoo import models

# Francs CFA (UEMOA / CEMAC) : libellé imposé, jamais de centimes.
CFA_CURRENCIES = ("XOF", "XAF")

# Odoo ships some labels in the singular ("Franc" for GNF) and others in the plural ("Euros").
# Only these words take an "s": foreign words ("Leu", "Baht") and custom labels are printed as they are.
SINGULAR_LABELS = {
    "cedi", "centavo", "centime", "dinar", "dirham", "escudo", "franc", "naira", "peso", "yen", "yuan",
}

# Written after the decimals of a currency without a subunit label.
FRACTION_LABELS = {1: "dixièmes", 2: "centièmes", 3: "millièmes"}


def _upper_first(text):
    return text[:1].upper() + text[1:]


def _fr_forms(label):
    """Return the singular and the plural of a currency label."""
    if label in SINGULAR_LABELS:
        return label, label + "s"
    # "francs guinéens" -> "franc guinéen", "francs congolais" -> "franc congolais",
    # "dollars des Bermudes" -> "dollar des Bermudes"
    noun, *complement = re.split(r"(?= d(?:e|es|u)\b| d')", label, maxsplit=1)
    return "".join([re.sub(r"(?<![ao]i)s\b", "", noun), *complement]), label


class ResCurrency(models.Model):
    _inherit = "res.currency"

    def _amount_to_text_fr(self, amount):
        """Return ``amount`` written in French words.

        The native ``amount_to_text`` follows the user language and its
        "... and ..." sentence is not translated in French in Odoo 19,
        so num2words is called directly with ``lang="fr"``.
        """
        self.ensure_one()
        integral, _sep, fractional = f"{abs(amount):.{self.decimal_places}f}".partition(".")
        integral, fractional = int(integral), int(fractional or 0)

        if self.name in CFA_CURRENCIES:
            return _upper_first(self._fr_words(integral, "franc CFA", "francs CFA"))

        # Labels are translatable: read them in an active French language if any (fr_FR, fr_CI...).
        fr_lang = next((code for code, _name in self.env["res.lang"].get_installed() if code.startswith("fr")), None)
        currency = self.with_context(lang=fr_lang) if fr_lang else self
        unit = (currency.currency_unit_label or "").lower() or self.name
        text = self._fr_words(integral, *_fr_forms(unit))
        if fractional:
            subunit = (currency.currency_subunit_label or "").lower() or FRACTION_LABELS.get(self.decimal_places, "")
            text += " et " + self._fr_words(fractional, *_fr_forms(subunit))
        return _upper_first(text)

    @staticmethod
    def _fr_words(number, singular, plural):
        """Number in words followed by its unit, with French agreement rules."""
        unit = singular if number < 2 else plural
        # "un million de francs", "deux milliards d'euros"
        link = ""
        if number and number % 1_000_000 == 0:
            link = "d'" if unit[:1] in "aeioué" else "de "
        return f"{num2words(number, lang='fr')} {link}{unit}".strip()

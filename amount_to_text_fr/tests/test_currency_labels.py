from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestCurrencyLabels(TransactionCase):

    def assertWords(self, code, amount, expected):
        self.assertEqual(self.env.ref(f"base.{code}")._amount_to_text_fr(amount), expected)

    def test_plural_of_singular_labels(self):
        self.assertWords("GNF", 0, "Zéro franc")
        self.assertWords("GNF", 1, "Un franc")
        self.assertWords("GNF", 2, "Deux francs")
        self.assertWords("GNF", 1000000, "Un million de francs")
        self.assertWords("MAD", 2500.5, "Deux mille cinq cents dirhams et cinquante centimes")
        self.assertWords("TND", 2.5, "Deux dinars et cinq cents millimes")

    def test_elision(self):
        self.assertWords("EUR", 1000000, "Un million d'euros")
        self.assertWords("JPY", 1000000, "Un million de yens")
        self.assertWords("UAH", 2000000, "Deux millions de hryvnia")

    def test_singular_of_custom_labels(self):
        currency = self.env.ref("base.GNF")
        for label, singular in (
            ("Francs guinéens", "Un franc guinéen"),
            ("Francs congolais", "Un franc congolais"),
            ("Dollars des Bermudes", "Un dollar des bermudes"),
        ):
            with self.subTest(label=label):
                currency.currency_unit_label = label
                self.assertWords("GNF", 1, singular)
                self.assertWords("GNF", 5000, f"Cinq mille {label.lower()}")

    def test_missing_labels(self):
        currency = self.env.ref("base.GBP")
        currency.write({"currency_unit_label": False, "currency_subunit_label": False})
        self.assertWords("GBP", 1000.5, "Mille GBP et cinquante centièmes")
        self.assertWords("GBP", 5.01, "Cinq GBP et un centième")

    def test_other_labels_unchanged(self):
        self.assertWords("RON", 5, "Cinq leu")
        self.assertWords("USD", 1.01, "Un dollar et un cent")
        self.assertWords("USD", 2, "Deux dollars")

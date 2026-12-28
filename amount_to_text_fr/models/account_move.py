from odoo import api, fields, models
from odoo.tools.misc import get_lang


class AccountMove(models.Model):
    _inherit = "account.move"

    amount_total_words_fr = fields.Char(
        string="Amount in Words (French)",
        compute="_compute_amount_total_words_fr",
    )

    @api.depends("amount_total", "currency_id")
    def _compute_amount_total_words_fr(self):
        for move in self:
            move.amount_total_words_fr = (
                move.currency_id._amount_to_text_fr(move.amount_total) if move.currency_id else False
            )

    @api.depends_context("lang")
    def _compute_amount_total_words(self):
        super()._compute_amount_total_words()
        if get_lang(self.env).code.startswith("fr"):
            for move in self.filtered("amount_total_words_fr"):
                move.amount_total_words = move.amount_total_words_fr

    def _has_native_amount_in_french(self):
        """Whether the native "Total amount of invoice in words" line already prints the French words."""
        self.ensure_one()
        return self.company_id.display_invoice_amount_total_words and get_lang(self.env).code.startswith("fr")

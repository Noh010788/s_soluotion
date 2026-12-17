# -*- coding: utf-8 -*-
from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    quotation_bank_id = fields.Many2one(
        "res.partner.bank",
        string="Quotation Bank Account",
        domain="[('partner_id', '=', company_id.partner_id)]",
        help="Bank account to print on this quotation.",
    )

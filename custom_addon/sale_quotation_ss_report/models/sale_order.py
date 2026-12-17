# -*- coding: utf-8 -*-
from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    quotation_company_partner_id = fields.Many2one(
        "res.partner",
        related="company_id.partner_id",
        string="Quotation Company Partner",
        readonly=True,
    )
    quotation_bank_id = fields.Many2one(
        "res.partner.bank",
        string="Quotation Bank Account",
        domain="[('partner_id', '=', quotation_company_partner_id)]",
        help="Bank account to print on this quotation.",
    )

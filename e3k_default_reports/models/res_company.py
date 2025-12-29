# -*- coding: utf-8 -*-
from odoo import models, fields


class ResCompany(models.Model):
    _inherit = "res.company"

    b_logo = fields.Binary(
        string="Becorp Logo",
        readonly=False
    )
    sale_order_terms = fields.Text(
        string='Default Sale Terms and Conditions',
        translate=True
    )

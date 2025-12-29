# -*- coding: utf-8 -*-

from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    invoice_print_report = fields.Selection(
        selection=[
            ('standard', 'Standard'),
            ('summary', 'Summary')
        ],
        help='Default print invoice',
        default='standard',
        required=True
    )

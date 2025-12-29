# -*- coding: utf-8 -*-

from odoo import models, fields, api


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    payment_tag = fields.Selection(related='sale_id.payment_tag', string='Étiquette paiement')

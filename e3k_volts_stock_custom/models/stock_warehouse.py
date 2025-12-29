from odoo import models, fields


class Warehouse(models.Model):
    _inherit = "stock.warehouse"

    e3k_shopify_out_type_id = fields.Many2one('stock.picking.type', 'Shopify Out Type', check_company=True)
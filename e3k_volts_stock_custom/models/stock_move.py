from odoo import models


class StockMove(models.Model):
    _inherit = 'stock.move'

    def _get_new_picking_values(self):
        values = super(StockMove, self)._get_new_picking_values()
        for move in self:
            if move.sale_line_id and move.sale_line_id.order_id._fields.get('shopify_order_id'):
                if move.sale_line_id.order_id.shopify_order_id:
                    shopify_picking_type_id = move.sale_line_id.order_id.warehouse_id.e3k_shopify_out_type_id.id
                    if shopify_picking_type_id:
                        values['picking_type_id'] = shopify_picking_type_id
        return values

# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def _create_invoices(self, grouped=False, final=False, date=None):
        moves = super(SaleOrder, self)._create_invoices(grouped=grouped, final=final)
        for order in self:
            if order.task_id and order.task_id.sale_line_id:
                order.partner_id = order.task_id.sale_line_id.order_id.partner_id.id
                addr = order.partner_id.address_get(['delivery', 'invoice'])
                order.partner_invoice_id = addr['invoice']
                for move in moves:
                    move.partner_id = order.task_id.sale_line_id.order_id.partner_id.id
        return moves

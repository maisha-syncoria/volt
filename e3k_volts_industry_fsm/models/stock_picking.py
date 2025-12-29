# -*- coding: utf-8 -*-

from odoo import models, fields, api


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def button_validate(self):
        if self.sale_id:
            task = self.env['project.task'].search([('sale_order_id', '=', self.sale_id.id), ('is_fsm', '=', True)], limit=1)
            if task:
                for line in task.sale_order_id.order_line.filtered(lambda x: not x.task_id and x.product_id.type == 'product'):
                    line.task_id = task.id
        return super(StockPicking, self).button_validate()

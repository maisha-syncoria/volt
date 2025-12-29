# -*- coding: utf-8 -*-

from odoo import models, fields


class AccountMove(models.Model):
    _inherit = 'account.move'

    def get_task_id(self):
        if self.invoice_line_ids and self.invoice_line_ids.mapped('sale_line_ids'):
            order_id = self.invoice_line_ids.mapped('sale_line_ids')[0].order_id
            tasks = order_id.tasks_ids.filtered(lambda x: x.is_fsm)
            if len(tasks) > 0:
                task = tasks[0]
                return {'product_id': task.product_id.name, 'lot_id': task.lot_id.name, 'name': task.name,
                        'description': task.description, 'date_installation': task.date_installation,
                        'date_last_maintenance': task.date_last_maintenance}


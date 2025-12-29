# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from dateutil.relativedelta import relativedelta


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    product_id = fields.Many2one('product.product', string="Article", related='lot_id.product_id', store=True)
    lot_id = fields.Many2one('stock.lot', string="Actif")
    payment_tag = fields.Selection([('paid', 'Payé'), ('to_be_paid', 'À payer')], compute='compute_has_down_payments', string='Étiquette paiement')
    to_down_pay = fields.Boolean(related='payment_term_id.to_down_pay', store=True)

    @api.depends('order_line.is_downpayment')
    def compute_has_down_payments(self):
        for rec in self:
            has_down_payments = rec.order_line.filtered(lambda sale_order_line: sale_order_line.is_downpayment)
            paid = False
            for line in has_down_payments:
                lines = line.invoice_lines.filtered(lambda x: x.price_subtotal > 0)
                for invoice_line in lines:
                    if invoice_line.move_id.state == 'posted' and invoice_line.move_id.amount_residual == 0.0:
                        paid = True
                    else:
                        paid = False
            if rec.payment_term_id.to_down_pay:
                if not paid:
                    rec.payment_tag = 'to_be_paid'
                else:
                    rec.payment_tag = 'paid'
            else:
                rec.payment_tag = ''

    def _cron_sale_order_next(self):
        lots = self.env['stock.lot'].search([('date_next_maintenance', '>=', fields.Date.context_today(self))])
        for lot in lots:
            today_delay = fields.Date.context_today(self) + relativedelta(months=+lot.delay_next_maintenance)
            if lot.date_next_maintenance == today_delay:
                order = self.env['sale.order'].search([('lot_id', '=', lot.id)])[-1]
                order.copy()


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    customer_code = fields.Char('Customer code')

    @api.onchange('customer_code')
    def onchange_customer_code(self):
        if self.product_id:
            self.customer_code = self.product_id.customer_code

    @api.onchange('product_id')
    def _onchange_product_id(self):
        domain = super(SaleOrderLine, self)._onchange_product_id()
        if self.product_id:
            self.customer_code = self.product_id.customer_code
        return domain

    def write(self, vals):
        res = super(SaleOrderLine, self).write(vals)
        lot = self.order_id.lot_id
        if 'task_id' in vals and vals['task_id'] and self.task_id.project_id.is_fsm:
            self.task_id.product_id = self.order_id.product_id.id
            self.task_id.lot_id = lot.id
            if lot.date_last_maintenance:
                self.env.cr.execute("UPDATE project_task SET date_last_maintenance = %s where id= %s",
                                    [lot.date_last_maintenance, self.task_id.id])
            if lot.date_next_maintenance:
                self.env.cr.execute("UPDATE project_task SET date_next_maintenance = %s where id= %s",
                                    [lot.date_next_maintenance, self.task_id.id])
            if lot.date_installation:
                self.env.cr.execute("UPDATE project_task SET date_installation = %s where id= %s",
                                    [lot.date_installation, self.task_id.id])
        return res

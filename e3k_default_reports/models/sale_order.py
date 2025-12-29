# -*- coding: utf-8 -*-
import re

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    invoice_print_report = fields.Selection(
        selection=[
            ('standard', 'Standard'),
            ('summary', 'Summary')
        ],
        help='Default print invoice',
        default='standard',
        required=True
    )
    invoice_text = fields.Html(
        string='Invoice text',
        translate=True
    )

    @api.onchange('partner_id')
    def _onchange_partner_id_warning(self):
        super(SaleOrder, self)._onchange_partner_id_warning()
        self.sale_note_termes = self.with_context(lang=self.partner_id.lang).env.company.sale_order_terms
        self.invoice_print_report = self.partner_id.invoice_print_report

    @api.model
    def _default_sale_note_terms(self):
        return self.env['ir.config_parameter'].sudo().get_param(
            'e3k_default_reports.use_sale_order_terms') and self.env.company.sale_order_terms or ''

    sale_note_termes = fields.Text('Sales Terms and conditions', default=_default_sale_note_terms)

    def _compute_print_default_code(self):
        return self.env['ir.config_parameter'] \
                   .sudo().get_param('e3k_default_reports.add_default_code_report') or False

    def _compute_add_default_taxes(self):
        return self.env['ir.config_parameter'] \
                   .sudo().get_param('e3k_default_reports.add_default_taxes') or False

    def _prepare_invoice(self):
        """
            Override
            Add new value in dict of invoice value
        :return: dictionary of value
        """
        res = super(SaleOrder, self)._prepare_invoice()
        res.update({
            'invoice_print_report': self.invoice_print_report,
            'invoice_text': self.invoice_text
        })
        return res


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    def get_name_no_ref(self):
        for rec in self:
            if rec.name:
                return re.sub(r'\[.*?\]', '', rec.name)

    def name_get(self):
        result = []
        for so_line in self.sudo():
            # name = '%s - %s' % (so_line.order_id.name, so_line.name and so_line.name.split('\n')[0] or so_line.product_id.name)
            # if so_line.order_partner_id.ref:
            #     name = '%s (%s)' % (name, so_line.order_partner_id.ref)
            name = so_line.product_id.name
            result.append((so_line.id, name))
        return result

    def get_sale_order_line_multiline_description_sale(self, product):
        return product.name

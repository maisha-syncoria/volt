# -*- coding: utf-8 -*-
import re

from odoo import models, fields


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    ref_seller_product_code = fields.Char('Vendor Product Code', compute="compute_ref_seller_product_code")
    has_seller_code = fields.Char('has seller  Code', compute="compute_ref_seller_product_code")

    def get_name_no_ref(self):
        for rec in self:
            if rec.name:
                return re.sub(r'\[.*?\]', '', rec.name)

    def compute_ref_seller_product_code(self):
        for rec in self:
            rec.ref_seller_product_code = ' '
            rec.has_seller_code = False

            if rec.partner_id:
                if rec.product_id.seller_ids:
                    for f in rec.product_id.seller_ids.filtered(lambda r: r.partner_id == rec.order_id.partner_id):
                        if f.product_code:
                            rec.ref_seller_product_code += str(f.product_code)
                            rec.has_seller_code = True

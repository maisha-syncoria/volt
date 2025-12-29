# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.osv import expression


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    customer_code = fields.Char('Customer code', readonly=True)
    is_actif = fields.Boolean("Est un actif ?")

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            seq = self.env['ir.sequence'].next_by_code('product.template') or '/'
            val['customer_code'] = seq
        return super(ProductTemplate, self).create(vals)

    @api.model
    def _name_search(self, name, args=None, operator='ilike', limit=100, name_get_uid=None):
        if name and operator in ('=', 'ilike', '=ilike', 'like', '=like'):
            args = args or []
            res = super(ProductTemplate, self)._name_search(name=name, args=args, operator=operator, limit=limit,
                                                           name_get_uid=name_get_uid)
            if not res:
                domain = [('customer_code', operator, name), ]
                return self._search(expression.AND([domain, args]), limit=limit, access_rights_uid=name_get_uid)
            return res
        return super(ProductTemplate, self)._name_search(name=name, args=args, operator=operator, limit=limit,
                                                        name_get_uid=name_get_uid)


class ProductProduct(models.Model):
    _inherit = 'product.product'

    @api.model
    def _name_search(self, name, args=None, operator='ilike', limit=100, name_get_uid=None):
        if name and operator in ('=', 'ilike', '=ilike', 'like', '=like'):
            args = args or []
            res = super(ProductProduct, self)._name_search(name=name, args=args, operator=operator, limit=limit,
                                                           name_get_uid=name_get_uid)
            if not res:
                domain = [('customer_code', operator, name), ]
                return self._search(expression.AND([domain, args]), limit=limit, access_rights_uid=name_get_uid)
            return res
        return super(ProductProduct, self)._name_search(name=name, args=args, operator=operator, limit=limit,
                                                        name_get_uid=name_get_uid)

# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class ResPartner(models.Model):
    _inherit = 'res.partner'

    count_lots = fields.Integer(compute="compute_count_lots")
    address = fields.Char(compute='get_address', store=True)

    def get_address(self):
        for rec in self:
            address = rec.street or ''
            address += ' ' + (rec.street2 or '')
            address += ' ' + (rec.city or '')
            address += ' ' + (rec.state_id.name or '')
            address += ' ' + (rec.zip or '')
            address += ' ' + (rec.country_id.name or '')
            rec.address = address

    def compute_count_lots(self):
        for rec in self:
            rec.count_lots = self.env['stock.lot'].search_count(['|', ('partner_id', '=', rec.id), ('partner_id', 'in', rec.child_ids.ids)])

    def action_view_production_lot(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "res_model": "stock.lot",
            "domain": ['|', ('partner_id', '=', self.id), ('partner_id', 'in', self.child_ids.ids)],
            "name": "Actifs",
            'view_mode': 'list,form',
        }

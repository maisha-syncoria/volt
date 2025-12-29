# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class AccountAnalyticLine(models.Model):
    _inherit = 'account.analytic.line'

    punch_in = fields.Float('Punch in')
    punch_out = fields.Float('Punch out')


    # ==================== Syncoria : For Punch in and puch_out read only for specific group ==================
    is_punc_in_out_readonly = fields.Boolean(default=False, compute='_is_punc_in_out_readonly')

    def _is_punc_in_out_readonly(self):
        for rec in self:
            if bool(self.env.user.has_group('e3k_volts_industry_fsm.group_edit_punch_in_out_timesheet')):
                rec.is_punc_in_out_readonly = False
            else:
                rec.is_punc_in_out_readonly = True

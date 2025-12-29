# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AccountPaymentTerm(models.Model):
    _inherit = 'account.payment.term'

    to_down_pay = fields.Boolean('Acompte à payer')

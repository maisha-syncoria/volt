# coding: utf-8
import logging

import psycopg2
from odoo import fields, models

_logger = logging.getLogger(__name__)


class E3KAccountAccount(models.Model):
    _inherit = 'account.account'

    def unlink_or_archive(self):
        for account in self:
            pass
            # not more support in odoo 18
            # code = account.code
            # try:
            #     value = 'account.account,%s' % (account.id,)
            #     self.env['ir.property'].sudo().search([('value_reference', '=', value)]).unlink()
            #     account.unlink()
            # except (psycopg2.Error, Exception):
            #     _logger.warning('Unable to remove the account %s. This account will be archived' % code)
            #     account.write({'deprecated': True})

# coding: utf-8
import logging

from odoo import fields, models

_logger = logging.getLogger(__name__)


class E3KAccountJournal(models.Model):
    _inherit = 'account.journal'

    default_account_id = fields.Many2one(
        ondelete='set null'
    )
    suspense_account_id = fields.Many2one(
        ondelete='set null'
    )

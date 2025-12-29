# -*- coding: utf-8 -*-
import re

from odoo import models


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    def get_name_no_ref(self):
        for rec in self:
            if rec.name:
                return re.sub(r'\[.*?\]', '', rec.name)


class StockMove(models.Model):
    _inherit = 'stock.move'

    def get_name_no_ref(self):
        for rec in self:
            if rec.name:
                return re.sub(r'\[.*?\]', '', rec.name)

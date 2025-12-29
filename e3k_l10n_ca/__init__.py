# -*- coding: utf-8 -*-
from . import models
from odoo import api, SUPERUSER_ID


# def _install_dependencies(cr):not more support in odoo 18
def _install_dependencies(env):
    env = api.Environment(env.cr, SUPERUSER_ID, {})


# def _update_accounting_config(cr, registry): # not more support in odoo 18
def _update_accounting_config(env):
    env = api.Environment(env.cr, SUPERUSER_ID, {})

    chart_template = env['account.chart.template']
    chart_template.e3k_update_accounting_conf()

    # Do not auto-install modules from manifest to avoid "Unmet dependencies" error
    # modules = env['ir.module.module'].search([('name', 'in', ['product_margin', 'sale_stock_margin'])])
    # modules.button_immediate_install()

# -*- coding: utf-8 -*-
{
    'name': 'E3K Canada - Accounting',
    'author': 'e3k',
    'website': 'https://www.e3k.co',
    'category': 'Accounting/Localizations/Account Charts',
    'depends': [
        'stock_account',
        'sale_stock_margin',
        'product_margin',
        'purchase_stock',
        'account_accountant',
        'accountant',
        'l10n_ca',
    ],
    'data': [
        # both file no more support in odoo 18
        # 'data/account.account.template.csv',
        # 'data/data.xml',
    ],
    # 'pre_init_hook': '_install_dependencies',
    'post_init_hook': '_update_accounting_config',
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}

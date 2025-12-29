{
    'name': 'E3k volts sale custom',
    'category': 'sale',
    'version': '1.0.0',
    'summary': 'This module extend sale to add custom features for Volts',
    'description': "This module extend sale to add custom features for Volts",
    'author': 'e3k',
    'depends': [
        'sale_stock', 'e3k_volts_stock_custom'
    ],
    'data': [
        "data/data.xml",
        "views/sale_view.xml",
        "views/account_payment_term_view.xml",
        "views/stock_picking_view.xml",
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
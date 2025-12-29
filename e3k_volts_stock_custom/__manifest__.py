{
    'name': 'E3k volts stock custom',
    'category': 'stock',
    'version': '1.0.1',
    'summary': 'This module extend stock to add custom features for Volts',
    'description': "This module extend stock to add custom features for Volts",
    'author': 'e3k',
    'depends': [
        'stock', 'calendar', 'sale'
    ],
    'data': [
        "data/data.xml",
        "views/menu_view.xml",
        "views/product_view.xml",
        "views/partner_view.xml",
        "views/stock_production_lot_view.xml",
        "views/stock_warehouse_views.xml",
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
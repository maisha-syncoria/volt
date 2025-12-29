# -*- coding: utf-8 -*-
{
    'name': "e3k Reports Volts",
    'license': 'LGPL-3',
    'summary': """
        """,

    'description': """
        Ce module modifie les rapports pdf Achat et Vente afin de les adapter aux besoins du client
    """,

    'author': "e3k Solutions",
    'website': "https://e3kco.odoopo.com",

    # for the full list
    'category': 'Report',
    'version': '1.0.1',

    # any module necessary for this one to work correctly
    'depends': ['e3k_volts_industry_fsm', 'e3k_default_reports', 'stock'],

    # always loaded
    'data': [
        'reports/worksheet_custom_report_template.xml',
        'reports/account_invoice_report.xml',
        'reports/sale_order_report.xml',
        'reports/delivery_report.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}

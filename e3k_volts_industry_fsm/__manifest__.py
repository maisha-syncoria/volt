{
    'name': 'E3k volts industry fsm',
    'category': 'industry',
    'version': '1.0.0',
    'summary': 'This module extend industry fsm to add custom features for Volts',
    'description': "This module extend industry fsm to add custom features for Volts",
    'author': 'e3k',
    'depends': [
        'calendar', 'industry_fsm', 'industry_fsm_stock', 'industry_fsm_sale', 'e3k_volts_sale_custom',
        'e3k_volts_stock_custom', 'timesheet_grid', 'e3k_volts_calendar_custom'
    ],
    'data': [
        "security/security.xml",
        "data/sequence.xml",
        "views/task_menu_view.xml",
        "views/project_task_view.xml",
        # "views/product_view.xml",
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
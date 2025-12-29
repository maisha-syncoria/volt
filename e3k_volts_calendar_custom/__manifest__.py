{
    'name': 'E3k volts calendar custom',
    'category': 'industry',
    'version': '1.0.2',
    'summary': 'This module extend calendar module to add custom features for Volts',
    'description': "This module extend calendar module to add custom features for Volts",
    'author': 'e3k',
    'depends': [
        'calendar', 'project', 'web'
    ],
    'data': [
        'views/calendar_view.xml',
    ],
    'assets': {
        'web.assets_backend': [
            ('replace',
             'calendar/static/src/views/attendee_calendar/common/attendee_calendar_common_popover.xml',
             'e3k_volts_calendar_custom/static/src/views/attendee_calendar/common/attendee_calendar_common_popover.xml'),

            'e3k_volts_calendar_custom/static/src/**/*.js',
        ]
    },
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}
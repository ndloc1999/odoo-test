{
    'name': "Loc Module Test",
    'version': '1.0',
    'depends': ['base', 'web'],
    'author': "Loc",
    'category': 'Uncategorized',
    'description': """
    Loc test module
    """,
    'data': [
        'security/people_security.xml',
        'security/ir.model.access.csv',
        'views/people_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'my_module/static/src/js/people_owl.js',
            'my_module/static/src/xml/people_owl.xml',
        ],
    },
    'installable': True,
    'application': True,
}
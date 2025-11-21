# -*- coding: utf-8 -*-
{
    'name': "streaming",

    'summary': "Plataforma de streaming",

    'description': """
streaming.
Proyecto realizado por Hugo Ramírez alumno de DAM en Ocaña.
Si algo falla no es culpa mia.
    """,

    'author': "DAM65",
    'website': "https://www.coca-colacompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'reports/usuario_report.xml',
        'views/views.xml',
        'views/templates.xml',
    ],
    'application': True,
    'installable': True,
    'auto_install': False,
    # only loaded in demonstration mode
    'demo': [],
}


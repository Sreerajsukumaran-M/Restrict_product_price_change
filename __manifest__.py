# -*- coding: utf-8 -*-
{
    'name': 'restrict product price changes',
    'version': '1.0',
    'summary': 'restrict product price changes',
    'category': 'Real Estate',
    'depends': ['product'],
    'data': [
        'security/ir.model.access.csv',
        'views/product_template_view.xml',
    ],
    'installable': True,
    'application': True,
}
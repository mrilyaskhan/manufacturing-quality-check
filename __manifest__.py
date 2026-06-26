# -*- coding: utf-8 -*-
{
    'name': 'Manufacturing Quality Check',
    'version': '18.0.1.0.0',
    'category': 'Manufacturing',
    'summary': 'Quality control checkpoints for manufacturing orders without the paid Quality app',
    'description': """
Manufacturing Quality Check
=============================
Adds a lightweight quality-control checkpoint to Manufacturing Orders,
blocking a production order from being marked "Done" until it passes
an inline quality check — no paid Quality app required.

Features
--------
* "Quality Check" tab on the Manufacturing Order with Pass/Fail/Pending state
* Configurable list of quality checkpoints per product (e.g. dimensions,
  finish, weight) via a simple checklist model
* MO "Mark as Done" blocked until all checkpoints pass
* Fail reason + corrective action notes, logged to chatter
* Quality Inspector security group — only inspectors can pass/fail a check
* Quality dashboard: Pass rate %, Failed checks list, by product/work order
    """,
    'author': 'Ilyas Khan',
    'website': 'https://github.com/',
    'license': 'LGPL-3',
    'depends': ['mrp'],
    'data': [
        'security/quality_security.xml',
        'security/ir.model.access.csv',
        'data/quality_sequence.xml',
        'views/quality_checkpoint_views.xml',
        'views/mrp_production_views.xml',
        'views/quality_check_views.xml',
        'views/quality_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}

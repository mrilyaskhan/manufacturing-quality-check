# -*- coding: utf-8 -*-
from odoo import models, fields


class QualityCheckpoint(models.Model):
    _name = 'quality.checkpoint'
    _description = 'Quality Checkpoint Template'
    _order = 'sequence, id'

    name = fields.Char(string='Checkpoint', required=True, help='e.g. "Dimensions within tolerance"')
    sequence = fields.Integer(default=10)
    product_tmpl_id = fields.Many2one(
        'product.template', string='Product',
        help='Leave empty to apply this checkpoint to all manufactured products.'
    )
    instructions = fields.Text(string='Instructions for Inspector')
    active = fields.Boolean(default=True)

# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    quality_check_ids = fields.One2many('quality.check', 'production_id', string='Quality Checks')
    quality_state = fields.Selection(
        [
            ('none', 'No Checks'),
            ('pending', 'Pending'),
            ('pass', 'All Passed'),
            ('fail', 'Has Failures'),
        ],
        string='Quality Status', compute='_compute_quality_state', store=True,
    )

    @api.depends('quality_check_ids.state')
    def _compute_quality_state(self):
        for production in self:
            states = production.quality_check_ids.mapped('state')
            if not states:
                production.quality_state = 'none'
            elif 'fail' in states:
                production.quality_state = 'fail'
            elif all(s == 'pass' for s in states):
                production.quality_state = 'pass'
            else:
                production.quality_state = 'pending'

    def action_generate_quality_checks(self):
        Checkpoint = self.env['quality.checkpoint']
        for production in self:
            checkpoints = Checkpoint.search([
                '|',
                ('product_tmpl_id', '=', production.product_id.product_tmpl_id.id),
                ('product_tmpl_id', '=', False),
            ])
            existing = production.quality_check_ids.mapped('checkpoint_id')
            new_checkpoints = checkpoints - existing
            for checkpoint in new_checkpoints:
                self.env['quality.check'].create({
                    'production_id': production.id,
                    'checkpoint_id': checkpoint.id,
                })

    def button_mark_done(self):
        for production in self:
            if production.quality_check_ids and production.quality_state != 'pass':
                raise UserError(_(
                    "This Manufacturing Order cannot be marked as Done: one or more "
                    "quality checks have not passed yet."
                ))
        return super().button_mark_done()

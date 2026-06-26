# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import AccessError


class QualityCheck(models.Model):
    _name = 'quality.check'
    _description = 'Quality Check'
    _order = 'id'

    name = fields.Char(string='Reference', default=_('New'), readonly=True, copy=False)
    production_id = fields.Many2one('mrp.production', string='Manufacturing Order',
                                     required=True, ondelete='cascade')
    checkpoint_id = fields.Many2one('quality.checkpoint', string='Checkpoint', required=True)
    instructions = fields.Text(related='checkpoint_id.instructions', readonly=True)
    state = fields.Selection(
        [
            ('pending', 'Pending'),
            ('pass', 'Pass'),
            ('fail', 'Fail'),
        ],
        string='Result', default='pending', tracking=True,
    )
    fail_reason = fields.Text(string='Fail Reason')
    corrective_action = fields.Text(string='Corrective Action')
    inspector_id = fields.Many2one('res.users', string='Inspector', readonly=True)
    check_date = fields.Datetime(string='Checked On', readonly=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code('quality.check') or _('New')
        return super().create(vals_list)

    def _check_inspector_rights(self):
        if not self.env.user.has_group('mrp_quality_check.group_quality_inspector'):
            raise AccessError(_("Only a Quality Inspector can record a check result."))

    def action_pass(self):
        self._check_inspector_rights()
        for check in self:
            check.write({
                'state': 'pass',
                'inspector_id': self.env.user.id,
                'check_date': fields.Datetime.now(),
            })
            check.production_id.message_post(
                body=_("Quality check '%s' PASSED by %s.") % (check.checkpoint_id.name, self.env.user.name)
            )

    def action_fail(self):
        self._check_inspector_rights()
        for check in self:
            check.write({
                'state': 'fail',
                'inspector_id': self.env.user.id,
                'check_date': fields.Datetime.now(),
            })
            check.production_id.message_post(
                body=_("Quality check '%s' FAILED by %s. Reason: %s") % (
                    check.checkpoint_id.name, self.env.user.name, check.fail_reason or _('Not specified')
                )
            )

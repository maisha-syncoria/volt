# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class CalendarEvent(models.Model):
    _inherit = 'calendar.event'

    project_id = fields.Many2one('project.project', "Projet")
    task_id = fields.Many2one('project.task', "Tâche")
    partner_id = fields.Many2one('res.partner', compute='get_partner_id', related='', store=True)

    @api.depends('user_id', 'task_id')
    def get_partner_id(self):
        for rec in self:
            if rec.task_id and rec.task_id.partner_id:
                rec.partner_id = rec.task_id.partner_id.id
            elif rec.user_id and rec.user_id.partner_id:
                rec.partner_id = rec.user_id.partner_id.id

    def write(self, vals):
        res = super(CalendarEvent, self).write(vals)
        if 'task_id' in vals and self.task_id:
            self.task_id.count_events = self.env['calendar.event'].search_count([('task_id', '=', self.task_id.id)])
        if 'partner_ids' in vals and self.task_id:
            for partner in self.partner_ids:
                if partner.user_ids and partner.user_ids[0].id not in self.task_id.user_ids.ids:
                    self.task_id.user_ids = [(4, partner.user_ids[0].id, None)]
        return res

    @api.model_create_multi
    def create(self, vals):
        rslt = super(CalendarEvent, self).create(vals)
        if 'partner_ids' in vals and rslt.task_id:
            for partner in rslt.partner_ids:
                if partner.user_ids and partner.user_ids[0].id not in rslt.task_id.user_ids.ids:
                    rslt.task_id.user_ids = [(4, partner.user_ids[0].id, None)]
        if 'task_id' in vals and rslt.task_id:
            rslt.task_id.count_events = self.env['calendar.event'].search_count([('task_id', '=', rslt.task_id.id)])
        return rslt


    def action_open_calendar_event_task(self):
        if self.task_id:

            return self.env['project.task'].browse(self.task_id.id).get_formview_action()
        return False


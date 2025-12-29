# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import models, fields
import datetime as dt
import pytz


class ProjectTaskCreateTimesheet(models.TransientModel):
    _inherit = 'project.task.create.timesheet'

    def save_timesheet(self):
        # Not calling super as def deprecated in hr_timesheet.
        # The wizard has to be moved to timesheet_grid in master.
        start = self.task_id.timer_start
        employee = self.env.user.employee_id
        user_tz = pytz.timezone(self.env.user.tz or employee and employee.tz or self._context.get('tz') or 'UTC')
        start = start.astimezone(pytz.timezone(str(user_tz)))
        date_start = start.hour + start.minute/60.0
        today = dt.datetime.now()
        a = today.astimezone(pytz.timezone(str(user_tz)))
        a = a.time()
        date_stop = a.hour + a.minute/60.0
        values = {
            'task_id': self.task_id.id,
            'project_id': self.task_id.project_id.id,
            'date': fields.Date.context_today(self),
            'name': self.description,
            'punch_in': date_start,
            'punch_out': date_stop,
            'user_id': self.env.uid,
            'unit_amount': self.task_id._get_rounded_hours(self.time_spent * 60),
        }
        self.task_id.user_timer_id.unlink()
        return self.env['account.analytic.line'].create(values)

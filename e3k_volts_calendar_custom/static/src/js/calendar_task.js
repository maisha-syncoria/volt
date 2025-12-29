// odoo.define('e3k_volts_calendar_custom.CalendarTask', function (require) {
// "use strict";
//
//
// var CalendarRenderer = require('web.CalendarRenderer');
// var CalendarView = require('web.CalendarView');
// var viewRegistry = require('web.view_registry');
// const CalendarPopover = require('@calendar/js/calendar_renderer')[Symbol.for("default")].AttendeeCalendarPopover;
//
//
// var AttendeeCalendarPopover = CalendarPopover.include({
//     events: _.extend({}, CalendarPopover.prototype.events, {
//         'click .o_cw_popover_task': '_onClickPopoverTask'
//     }),
//
//     _onClickPopoverTask: function (ev) {
//         ev.preventDefault();
//         self = this;
//         this._rpc({
//                 model: 'calendar.event',
//                 method: 'read',
//                 args: [[parseInt(this.event.id)], ['task_id']],
//                 }).then(function (result) {
//                     if (result && result[0].task_id) {
//                         self.do_action({
//                             type: 'ir.actions.act_window',
//                             res_model: 'project.task',
//                             res_id: result[0].task_id[0],
//                             views: [[false, 'form']],
//                             target: 'current'
//                         });
//                     }
//         });
//     },
//
// });
//
// });

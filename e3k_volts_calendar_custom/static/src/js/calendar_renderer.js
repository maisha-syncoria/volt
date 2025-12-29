// odoo.define('e3k_volts_calendar_custom.CalendarRenderer', function (require) {
// "use strict";
//
//
// var AbstractRenderer = require('web.AbstractRenderer');
//
//
// var BoardController = AbstractRenderer.extend({
//     template: 'CalendarView',
//     custom_events: _.extend({}, AbstractRenderer.prototype.custom_events || {}, {
//         task_event: '_onTaskEvent',
//     }),
//
//
//     _onTaskEvent: function (event) {
//         this._unselectEvent();
//         this.trigger_up('deleteRecord', {id: event.data.id});
//     },
//
//
// });
//
// return BoardController;
//
// });

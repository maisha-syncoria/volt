/** @odoo-module **/

import { AttendeeCalendarCommonPopover } from "@calendar/views/attendee_calendar/common/attendee_calendar_common_popover";
import { patch } from "@web/core/utils/patch";

patch(AttendeeCalendarCommonPopover.prototype, {
    get isTaskShown() {
        debugger
        return Boolean(this.props.record.rawRecord.task_id);
    },

    async onTaskShowEvent() {
        const action = await this.orm.call("calendar.event", "action_open_calendar_event_task", [
            this.props.record.id,
        ]);
        this.actionService.doAction(action);
    }
});
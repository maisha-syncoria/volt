# -*- coding: utf-8 -*-

from odoo import models, fields, api
from dateutil.relativedelta import relativedelta
from odoo.tools import float_compare, float_round


class ProjectTask(models.Model):
    _inherit = 'project.task'

    name = fields.Char(copy=False, default='New')
    product_id = fields.Many2one('product.product', string="Article", related='lot_id.product_id', store=True)
    date_next_maintenance = fields.Date('Date next maintenance')
    lot_id = fields.Many2one('stock.lot', string="Actif")
    date_installation = fields.Date("Date d'installation")
    date_last_maintenance = fields.Date("Date dernier service")
    date_maintenance = fields.Date("Date maintenance", default=fields.Date.today())
    count_events = fields.Integer()
    payment_tag = fields.Selection(related='sale_line_id.order_id.payment_tag', string='Étiquette paiement')

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get('name', 'New') == 'New':
                val['name'] = self.env['ir.sequence'].next_by_code('project.task') or 'New'
        result = super(ProjectTask, self).create(vals)
        return result

    @api.onchange('date_installation')
    def onchange_date_installation(self):
        if self.date_installation:
            self.date_last_maintenance = self.date_installation
            self.date_next_maintenance = self.date_installation + relativedelta(years=+1)

    @api.onchange('product_id', 'lot_id')
    def onchange_product_id(self):
        if self.lot_id:
            self.date_next_maintenance = self.lot_id.date_next_maintenance
            self.date_installation = self.lot_id.date_installation
            self.date_last_maintenance = self.lot_id.date_last_maintenance

    def action_fsm_validate(self):
        super(ProjectTask, self).action_fsm_validate()
        self.lot_id.date_last_maintenance = self.date_maintenance
        self.date_last_maintenance = self.date_maintenance
        self.lot_id.date_next_maintenance = self.date_maintenance + relativedelta(years=+1)
        self.date_next_maintenance = self.date_maintenance + relativedelta(years=+1)

    def write(self, vals):
        res = super(ProjectTask, self).write(vals)
        if 'date_next_maintenance' in vals:
            self.lot_id.date_next_maintenance = self.date_next_maintenance
            self.lot_id.date_installation = self.date_installation
            self.lot_id.date_last_maintenance = self.date_last_maintenance
        return res

    def action_view_events(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "res_model": "calendar.event",
            "name": "Planification",
            'view_mode': 'calendar,form',
            "context": {'default_task_id': self.id, 'default_project_id': self.project_id.id,
                        'default_partner_id': self.partner_id.id, 'default_name': self.name,
                        'default_location': self.partner_id.address,
                        'default_partner_ids': [(6, 0, [u.partner_id.id for u in self.user_ids])]}
        }

    def _validate_stock(self):
        self.ensure_one()
        all_fsm_sn_moves = self.env['stock.move']
        ml_to_create = []
        for so_line in self.sale_order_id.order_line:
            if not (so_line.task_id.is_fsm or so_line.project_id.is_fsm or so_line.fsm_lot_id):
                continue
            qty = so_line.product_uom_qty - so_line.qty_delivered
            fsm_sn_moves = self.env['stock.move']
            if not qty:
                continue
            for last_move in so_line.move_ids.filtered(
                    lambda p: p.state not in ['done', 'cancel'] and p.quantity < qty):
                move = last_move
                fsm_sn_moves |= last_move
                while move.move_orig_ids.filtered(lambda m: m.quantity < qty):
                    move = move.move_orig_ids
                    fsm_sn_moves |= move
            for fsm_sn_move in fsm_sn_moves:
                ml_vals = fsm_sn_move._prepare_move_line_vals(quantity=0)
                ml_vals['qty_done'] = qty - fsm_sn_move.quantity
                ml_vals['lot_id'] = so_line.fsm_lot_id.id
                ml_to_create.append(ml_vals)
            all_fsm_sn_moves |= fsm_sn_moves
        self.env['stock.move.line'].create(ml_to_create)

        def is_fsm_material_picking(picking, task):
            for move in picking.move_ids:
                # Fixme: Fixed by E3K (alalmi@e3k.co)
                if not move.sale_line_id and move.mapped('move_dest_ids.sale_line_id'):
                    sale_lines = move.mapped('move_dest_ids.sale_line_id')
                    if len(sale_lines) > 1:
                        sol = sale_lines[0]
                    else:
                        sol = sale_lines
                else:
                    sol = move.sale_line_id
                if sol.fsm_lot_id:
                    continue
                if not (sol.product_id != task.project_id.timesheet_product_id \
                        and sol != task.sale_line_id \
                        and sol.product_uom_qty != 0 \
                        and sol.task_id == task):
                    return False
            return True

        pickings_to_do = self.sale_order_id.picking_ids.filtered(
            lambda p: p.state not in ['done', 'cancel'] and is_fsm_material_picking(p, self))
        # set the quantity done as the initial demand before validating the pickings
        for move in pickings_to_do.move_ids:
            if move.state in ('done', 'cancel') or move in all_fsm_sn_moves:
                continue
            rounding = move.product_uom.rounding
            if float_compare(move.quantity, move.product_uom_qty, precision_rounding=rounding) < 0:
                qty_to_do = float_round(
                    move.product_uom_qty - move.quantity,
                    precision_rounding=rounding,
                    rounding_method='HALF-UP')
                move._set_quantity_done(qty_to_do)
        pickings_to_do.with_context(skip_sms=True, cancel_backorder=True).button_validate()

    @api.depends('sale_line_id', 'project_id', 'partner_id.commercial_partner_id')
    def _compute_sale_order_id(self):
        for task in self:
            sale_order_id = task.sale_order_id or self.env["sale.order"]
            if task.sale_line_id:
                sale_order_id = task.sale_line_id.sudo().order_id
            elif task.project_id.sale_order_id:
                sale_order_id = task.project_id.sale_order_id
            # FIX E3K remove code that make sale_order_id false if partner is not the same
            if sale_order_id and not task.partner_id:
                task.partner_id = sale_order_id.partner_id
            task.sale_order_id = sale_order_id






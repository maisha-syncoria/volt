# -*- coding: utf-8 -*-

from odoo import models, fields, api
from dateutil.relativedelta import relativedelta


class StockProductionLot(models.Model):
    _inherit = 'stock.lot'

    date_next_maintenance = fields.Date('Date next maintenance')
    date_installation = fields.Date("Date d'installation")
    date_last_maintenance = fields.Date("Date dernier service")
    partner_id = fields.Many2one('res.partner', string="Contact")
    address = fields.Char("Adresse")
    count_tasks = fields.Integer(compute="compute_count_tasks")
    is_actif = fields.Boolean(related='product_id.is_actif', store=True)
    delay_next_maintenance = fields.Integer('Délai pour créer maintenance')
    manufacturer = fields.Char('Fabricant')
    installed_by = fields.Selection([('volts', 'Volts Energies'), ('other', 'Autres')], string="Installé par")
    location_generator = fields.Char(string="Emplacement génératrice")
    model_number_engine = fields.Char('Numéro de Modèle Moteur')
    serial_number_engine = fields.Char('Numéro de série Moteur')
    ats_number_engine = fields.Char('ATS numéro de Modèle')
    ats_number_serial = fields.Char('ATS numéro de série')
    fuel_type = fields.Char('Type de carburant')
    kind_voltage = fields.Char('Voltage AC')
    application = fields.Char('Application')
    battery = fields.Char('Batterie')
    date_replace_battery = fields.Date('Date de remplacement batterie')
    candle_id = fields.Char(string="Bougies")
    air_filter_id = fields.Char(string="Filtre à air")
    air_filter_pre_cleaner_id = fields.Char(string="Filtre à air (pre-cleaner)")
    oil_filter_id = fields.Char(string="Filtre à huile")
    fuel_filter_id = fields.Char(string="Filtre à carburant")
    fuel_filter_secondary_id = fields.Char(string="Filtre à carburant (secondaire)")
    water_filter_id = fields.Char(string="Filtre à eau")
    separator_filter_id = fields.Char(string="Filtre séparateur")
    glycol_filter_id = fields.Char(string="Filtre à glycol")
    glycol_qty_id = fields.Char(string="Qlycol & Qté")
    oil_qty_id = fields.Char(string="Huile & Qté")
    radiator_cap_id = fields.Char(string="Bouchon Radiateur")
    engine_heater_id = fields.Char(string="Chauffe Moteur")
    belt_id = fields.Char(string="Courroie")
    starter_id = fields.Char(string="Démarreur")
    alternator_model_id = fields.Char(string="Modèle Altérnateur")
    pump_id = fields.Char(string="Pompe")
    radiator_id = fields.Char(string="Radiateur")
    alternator_serial_id = fields.Char(string="Série Alternateur")
    thermostat_gasket_id = fields.Char(string="Thermostat/Gasket")

    def compute_count_tasks(self):
        for rec in self:
            rec.count_tasks = self.env['project.task'].search_count([('lot_id', '=', rec.id)])

    @api.onchange('date_installation')
    def onchange_date_installation(self):
        if self.date_installation:
            self.date_last_maintenance = self.date_installation
            self.date_next_maintenance = self.date_installation + relativedelta(years=+1)

    @api.onchange('partner_id')
    def onchange_partner_address(self):
        if self.partner_id:
            address = self.partner_id.street or ''
            address += ' ' + (self.partner_id.street2 or '')
            address += ' ' + (self.partner_id.city or '')
            address += ' ' + (self.partner_id.state_id.name or '')
            address += ' ' + (self.partner_id.zip or '')
            address += ' ' + (self.partner_id.country_id.name or '')
            self.address = address

    def action_view_tasks(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "res_model": "project.task",
            "domain": [['lot_id', '=', self.id]],
            "name": "Interventions",
            'view_mode': 'list,form',
        }


# coding: utf-8
import logging

from odoo import api, Command, models

_logger = logging.getLogger(__name__)

ACCOUNT_CODE_DIGITS = 4
def _get_ids_list(records_list):
    ids_list = []
    for item in records_list:
        if item:
            ids_list.append(item.id)
    return ids_list


# class AccountChartTemplate(models.Model):  # not more support in odoo 18
class AccountChartTemplate(models.AbstractModel):
    _inherit = 'account.chart.template'

    @api.model
    def _update_account_to_not_delete(self, company):
        account_1151 = self.env.ref('l10n_ca.%s_chart1151_en' % company.id, False)
        if account_1151:
            account_1151.with_context(lang='fr_CA').write({
                'name': 'Comptes clients',
            })
        account_2111 = self.env.ref('l10n_ca.%s_chart2111_en' % company.id, False)
        if account_2111:
            account_2111.with_context(lang='fr_CA').write({
                'name': 'Comptes fournisseurs',
            })
        account_411 = self.env.ref('l10n_ca.%s_chart411_en' % company.id, False)
        if account_411:
            account_411.with_context(lang='fr_CA').write({
                'name': 'Ventes',
            })
        account_5111 = self.env.ref('l10n_ca.%s_chart5111_en' % company.id, False)
        if account_5111:
            account_5111.with_context(lang='fr_CA').write({
                'name': 'Coût des marchandises vendues',
            })

    @api.model
    def _update_account_template_to_not_delete(self):
        account_1151 = self.env.ref('l10n_ca.chart1151_en', False)
        if account_1151:
            account_1151.with_context(lang='fr_CA').write({
                'code': '1200',
                'name': 'Comptes clients',
                'e3k_ca_chart': True,
            })
        account_2111 = self.env.ref('l10n_ca.chart2111_en', False)
        if account_2111:
            account_2111.with_context(lang='fr_CA').write({
                'code': '2100',
                'name': 'Comptes fournisseurs',
                'e3k_ca_chart': True,
            })
        account_411 = self.env.ref('l10n_ca.chart411_en', False)
        if account_411:
            account_411.with_context(lang='fr_CA').write({
                'code': '4100',
                'name': 'Ventes',
                'e3k_ca_chart': True,
            })
        account_5111 = self.env.ref('l10n_ca.chart5111_en', False)
        if account_5111:
            account_5111.with_context(lang='fr_CA').write({
                'code': '5100',
                'name': 'Coût des marchandises vendues',
                'e3k_ca_chart': True,
                'user_type_id': self.env.ref('account.data_account_type_direct_costs').id
            })
        # account_2171 = self.env.ref('l10n_ca.chart2171_en', False)
        # if account_2171:
        #     account_2171.with_context(lang='fr_CA').write({
        #         'code': '',
        #         'name': '',
        #         'e3k_ca_chart': True,
        #     })
        # account_1145 = self.env.ref('l10n_ca.chart1145_en', False)
        # if account_1145:
        #     account_1145.with_context(lang='fr_CA').write({
        #         'code': '',
        #         'name': '',
        #         'e3k_ca_chart': True,
        #     })
        # account_1141 = self.env.ref('l10n_ca.chart1141_en', False)
        # if account_1141:
        #     account_1141.with_context(lang='fr_CA').write({
        #         'code': '',
        #         'name': '',
        #         'e3k_ca_chart': True,
        #     })

    @api.model
    def _get_accounts_mapping(self):
        current_liabilities = self.env.ref('account.data_account_type_current_liabilities', None)
        res = {
            '111001': {
                'name': 'Petite caisse',
                'code': '1050',
            },
            '112001': {
                'name': 'Compte bancaire en suspens',
                'code': '1103',
            },
            '112002': {
                'name': 'Compte courant canadien - Encaissements en circulation',
                'en_name': 'Operating Account - Outstanding receipts',
                'code': '1101',
            },
            '112003': {
                'name': 'Compte courant canadien - Paiements en circulation',
                'en_name': 'Operating Account - Outstanding payments',
                'code': '1102',
            },
            '112004': {
                'name': 'Compte courant canadien',
                'en_name': 'Operating Account',
                'code': '1100',
            },
            '113001': {
                'name': 'Transfert inter-banques',
                'en_name': 'Bank transfer',
                'code': '1191',
            },
            '1151000': {
                'name': 'Comptes clients',
                'code': '1200',
            },
            '211100': {
                'name': 'Comptes fournisseurs',
                'code': '2100',
            },
            '213100': {
                'name': 'TPS/TVH perçue sur les ventes',
                'en_name': 'GST/HST charged on sales',
                'code': '2400',
            },
            '118100': {
                'name': 'TPS/TVH payée sur les achats',
                'en_name': 'GST/HST paid on purchases',
                'code': '2410',
            },
            '213200': {
                'name': 'TVQ perçue sur les ventes',
                'en_name': 'QST charged on sales',
                'code': '2430',
            },
            '118200': {
                'name': 'TVQ payée sur les achats',
                'en_name': 'QST paid on purchases',
                'code': '2440',
            },
            '411000': {
                'name': 'Ventes',
                'en_name': 'Sales',
                'code': '4100',
            },
            '511100': {
                'name': 'Coût des marchandises vendues',
                'code': '5100',
                'en_name': 'Cost of goods sold',
                'user_type_id': self.env.ref('account.data_account_type_direct_costs').id
            },
            '999001': {
                'name': 'Perte sur encaisse',
                'code': '9900',
            },
            '999002': {
                'name': 'Gain sur encaisse',
                'code': '9910',
            },
        }
        if current_liabilities:
            res['213100']['user_type_id'] = current_liabilities.id
            res['118100']['user_type_id'] = current_liabilities.id
            res['213200']['user_type_id'] = current_liabilities.id
            res['118200']['user_type_id'] = current_liabilities.id

        return res

    @api.model
    def create_taxes(self, company):
        account_2440 = self.env['account.account'].search([
            ('code', '=', '2440'),
            ('company_id', '=', company.id),
        ], limit=1)
        account_2410 = self.env['account.account'].search([
            ('code', '=', '2410'),
            ('company_id', '=', company.id),
        ], limit=1)

        country_canada = self.env.ref('base.ca')
        self.env['account.tax'].create({
            'country_id': country_canada.id,
            'name': 'TPS-TVQ 50%',
            'amount_type': 'percent',
            'type_tax_use': 'purchase',
            'amount': 6.9659,
            'description': '6.966%',
            'active': True,
            'price_include': True,
            'include_base_amount': True,
            'company_id': company.id,
            'tax_group_id': self.env.ref('account.tax_group_taxes').id,
            'invoice_repartition_line_ids': [
                Command.create({
                    'repartition_type': 'base',
                    'factor_percent': 0.0,
                    'company_id': company.id
                }),
                Command.create({
                    'repartition_type': 'tax',
                    'factor_percent': 33.39,
                    'account_id': account_2410.id,
                    'company_id': company.id
                }),
                Command.create({
                    'repartition_type': 'tax',
                    'factor_percent': 66.61,
                    'company_id': company.id,
                    'account_id': account_2440.id
                }),
            ],
            'refund_repartition_line_ids': [
                Command.create({
                    'repartition_type': 'base',
                    'factor_percent': 0.0,
                    'company_id': company.id
                }),
                Command.create({
                    'repartition_type': 'tax',
                    'factor_percent': 33.39,
                    'account_id': account_2410.id,
                    'company_id': company.id
                }),
                Command.create({
                    'repartition_type': 'tax',
                    'factor_percent': 66.61,
                    'company_id': company.id,
                    'account_id': account_2440.id
                }),
            ],
        })

    @api.model
    def update_taxes(self, company):
        # Update company configuration of taxes
        tax_purchase = self.env.ref('l10n_ca.%s_gstqst_purc_en' % company.id, False)
        tax_sale = self.env.ref('l10n_ca.%s_gstqst_sale_en' % company.id, False)
        vals = {}
        if tax_purchase:
            vals['account_purchase_tax_id'] = tax_purchase.id
        if tax_sale:
            vals['account_sale_tax_id'] = tax_sale.id
        if vals:
            company.write(vals)

        # Archive Taxes
        to_archive = self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sale_bc_gst_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_bc_sale_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_mb_sale_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sk_sale_en' % company.id, False) or self.env['account.tax']

        to_archive += self.env.ref('l10n_ca.%s_gstpst_bc_purc_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_mb_purc_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sk_purc_en' % company.id, False) or self.env['account.tax']

        to_archive += self.env.ref('l10n_ca.%s_gstpst_sale_mb_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sale_sk_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_sk_sale_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_bc_sale_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_mb_sale_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sale_mb_gst_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_sale_sk_gst_en' % company.id, False) or self.env['account.tax']

        to_archive += self.env.ref('l10n_ca.%s_gstpst_purc_bc_gst_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_purc_mb_gst_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_sk_purc_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_bc_purc_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_pst_mb_purc_en' % company.id, False) or self.env['account.tax']
        to_archive += self.env.ref('l10n_ca.%s_gstpst_purc_sk_gst_en' % company.id, False) or self.env['account.tax']


        to_archive.write({'active': False})

        # Update Taxes
        AccountTax = self.env['account.tax'].with_context(active_test=False, lang='fr_CA')
        AccountTax.search([('description', '=', 'HST 13%')]).write({
            'description': 'TVH 13%'
        })
        AccountTax.search([('description', '=', 'HST 15%')]).write({
            'description': 'TVH 15%'
        })
        AccountTax.search([('description', '=', 'GST 5%')]).write({
            'description': 'TPS 5%'
        })
        AccountTax.search([('description', '=', 'GST + QST')]).write({
            'description': 'TPS + TVQ'
        })
        AccountTax.search([('description', '=', 'QST 9.975%')]).write({
            'description': 'TVQ 9.975%'
        })

        # Create Tax groups
        country_canada = self.env.ref('base.ca')
        tax_group_purchase = self.env['account.tax'].create({
            'country_id': country_canada.id,
            'name': 'Included taxes for purchases QC',
            'amount_type': 'group',
            'type_tax_use': 'purchase',
            'active': True,
            'company_id': company.id
        })
        tax_group_purchase.with_context(lang='fr_CA').write({
            'name': 'Taxes incluses sur les achats QC',
        })
        tax_group_sale = self.env['account.tax'].create({
            'country_id': country_canada.id,
            'name': 'Included taxes for sales QC',
            'amount_type': 'group',
            'type_tax_use': 'sale',
            'active': True,
            'company_id': company.id
        })
        tax_group_sale.with_context(lang='fr_CA').write({
            'name': 'Taxes incluses sur les ventes QC',
        })

        # Update FR Name
        tax = self.env.ref('l10n_ca.%s_hst13_sale_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TVH sur les ventes - 13%'
            })
        tax = self.env.ref('l10n_ca.%s_hst15_sale_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TVH sur les ventes - 15%'
            })
        tax = self.env.ref('l10n_ca.%s_gst_sale_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TPS sur les ventes - 5%'
            })
            tax_copy = tax.copy({
                'name': 'GST for sales - 5% Included',
                'price_include': True,
                'company_id': company.id,
            })
            tax_copy.with_context(lang='fr_CA').write({
                'name': 'TPS sur les ventes - 5% Incluse',
            })
            tax_group_sale.write({
                'children_tax_ids': [Command.link(tax_copy.id)]
            })
        tax = self.env.ref('l10n_ca.%s_hst13_purc_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TVH sur les achats - 13%'
            })
        tax = self.env.ref('l10n_ca.%s_hst15_purc_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TVH sur les achats - 15%'
            })
        tax = self.env.ref('l10n_ca.%s_gst_purc_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TPS sur les achats - 5%'
            })
            tax_copy = tax.copy({
                'name': 'GST for purchases - 5% Included',
                'price_include': True,
                'company_id': company.id,
            })
            tax_copy.with_context(lang='fr_CA').write({
                'name': 'TPS sur les achats - 5% Incluse'
            })
            tax_group_purchase.write({
                'children_tax_ids': [Command.link(tax_copy.id)]
            })
        tax = self.env.ref('l10n_ca.%s_qst_sale_en' % company.id, False)
        if tax:
            tax_copy = tax.copy({
                'name': 'QST for sales - 9.975% Included',
                'price_include': True,
                'company_id': company.id,
            })
            tax_copy.with_context(lang='fr_CA').write({
                'name': 'TVQ sur les ventes - 9.975% Incluse'
            })
            tax_group_sale.write({
                'children_tax_ids': [Command.link(tax_copy.id)]
            })
        tax = self.env.ref('l10n_ca.%s_qst_purc_en' % company.id, False)
        if tax:
            tax_copy = tax.copy({
                'name': 'QST for purchases - 9.975% Included',
                'price_include': True,
                'company_id': company.id,
            })
            tax_copy.with_context(lang='fr_CA').write({
                'name': 'TVQ sur les achats - 9.975% Incluse'
            })
            tax_group_purchase.write({
                'children_tax_ids': [Command.link(tax_copy.id)]
            })
        tax = self.env.ref('l10n_ca.%s_gstqst_sale_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TPS +TVQ sur les ventes'
            })
        tax = self.env.ref('l10n_ca.%s_gstqst_purc_en' % company.id, False)
        if tax:
            tax.with_context(lang='fr_CA').write({
                'name': 'TPS +TVQ sur les achats'
            })

        # Update Tax groups
        AccountTaxGroup = self.env['account.tax.group'].with_context(active_test=False, lang='fr_CA')
        for tax_grp in AccountTaxGroup.search([('name', 'ilike', 'GST%')]):
            tax_grp.write({
                'name': tax_grp.name.upper().replace('GST', 'TPS')
            })
        for tax_grp in AccountTaxGroup.search([('name', 'ilike', 'PST%')]):
            tax_grp.write({
                'name': tax_grp.name.upper().replace('PST', 'TVP')
            })
        for tax_grp in AccountTaxGroup.search([('name', 'ilike', 'QST%')]):
            tax_grp.write({
                'name': tax_grp.name.upper().replace('QST', 'TVQ')
            })
        for tax_grp in AccountTaxGroup.search([('name', 'ilike', 'HST%')]):
            tax_grp.write({
                'name': tax_grp.name.upper().replace('HST', 'TVH')
            })

    @api.model
    def update_fiscal_positions(self, company):
        ref = self.env.ref

        # Remove account mapping
        search_ids = [
            ref('l10n_ca.%s_fiscal_position_template_ab_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_bc_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_mb_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_nb_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_nl_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_ns_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_nt_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_nu_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_on_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_pe_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_qc_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_sk_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_yt_en' % company.id, False),
            ref('l10n_ca.%s_fiscal_position_template_intl_en' % company.id, False),
        ]
        to_unlink = self.env['account.fiscal.position.account'].search(
            [('position_id', 'in', _get_ids_list(search_ids))])
        to_unlink.unlink()

        # Update Tax mapping
        ontario_fiscal_position = ref('l10n_ca.%s_fiscal_position_template_on_en' % company.id, False)
        search_ids = [
            # Nouveau Brunswick (NB)
            ref('l10n_ca.%s_fiscal_position_template_nb_en' % company.id, False),

            # Terre-Neuve et Labrador
            ref('l10n_ca.%s_fiscal_position_template_nl_en' % company.id, False),

            # Nouvelle-Écosse (NS)
            ref('l10n_ca.%s_fiscal_position_template_ns_en' % company.id, False),

            # Îles du Prince-Édouard
            ref('l10n_ca.%s_fiscal_position_template_pe_en' % company.id, False),

            # Ontario (ON)
            ontario_fiscal_position
        ]
        to_update = self.env['account.fiscal.position.tax'].search([('position_id', 'in', _get_ids_list(search_ids))])
        purchase_tax = ref('l10n_ca.%s_hst15_purc_en' % company.id, False)
        sale_tax = ref('l10n_ca.%s_hst15_sale_en' % company.id, False)
        purchase_tax_13 = ref('l10n_ca.%s_hst13_purc_en' % company.id, False)
        sale_tax_13 = ref('l10n_ca.%s_hst13_sale_en' % company.id, False)

        if purchase_tax:
            to_update.filtered(
                lambda t: t.tax_src_id.type_tax_use == 'purchase' and t.position_id != ontario_fiscal_position).write({
                'tax_dest_id': purchase_tax.id
            })
        if sale_tax:
            to_update.filtered(
                lambda t: t.tax_src_id.type_tax_use == 'sale' and t.position_id != ontario_fiscal_position).write({
                'tax_dest_id': sale_tax.id
            })

        if purchase_tax_13:
            to_update.filtered(
                lambda t: t.tax_src_id.type_tax_use == 'purchase' and t.position_id == ontario_fiscal_position).write({
                'tax_dest_id': purchase_tax_13.id
            })
        if sale_tax_13:
            to_update.filtered(
                lambda t: t.tax_src_id.type_tax_use == 'sale' and t.position_id == ontario_fiscal_position).write({
                'tax_dest_id': sale_tax_13.id
            })

    @api.model
    def update_tax_accounts(self, company):
        account_2400 = self.env['account.account'].search([
            ('code', '=', '2400'),
            ('company_id', '=', company.id),
        ], limit=1)
        account_2410 = self.env['account.account'].search([
            ('code', '=', '2410'),
            ('company_id', '=', company.id),
        ], limit=1)

        if account_2400:
            sale_taxes = self.env.ref('l10n_ca.%s_hst13_sale_en' % company.id, False) or self.env['account.tax']
            sale_taxes += self.env.ref('l10n_ca.%s_hst15_sale_en' % company.id, False) or self.env['account.tax']
            repartition_lines = sale_taxes.mapped('invoice_repartition_line_ids') + sale_taxes.mapped('refund_repartition_line_ids')
            repartition_lines.filtered(lambda l: l.repartition_type == 'tax').write({
                'account_id': account_2400.id
            })
        if account_2410:
            purchase_taxes = self.env.ref('l10n_ca.%s_hst13_purc_en' % company.id, False) or self.env['account.tax']
            purchase_taxes += self.env.ref('l10n_ca.%s_hst15_purc_en' % company.id, False) or self.env['account.tax']
            repartition_lines = purchase_taxes.mapped('invoice_repartition_line_ids') + purchase_taxes.mapped(
                'refund_repartition_line_ids')
            repartition_lines.filtered(lambda l: l.repartition_type == 'tax').write({
                'account_id': account_2410.id
            })

    @api.model
    def update_accounts(self, company):
        AccountAccount = self.env['account.account']

        # Update some accounts based on the mapp returned by '_get_accounts_mapping'.
        accounts_mapping = self._get_accounts_mapping()
        accounts_to_update = AccountAccount.search([
            ('code', 'in', list(accounts_mapping.keys())),
            ('company_id', '=', company.id)
        ])
        en_langs = self.env['res.lang'].sudo().search([('active', '=', True), ('code', 'ilike', 'en_%')])
        for account in accounts_to_update:
            try:
                account_map = accounts_mapping.get(account.code)
                if 'en_name' in account_map:
                    en_name = account_map.pop('en_name')
                    for lang in en_langs:
                        account.with_context(lang=lang.code).write({'name': en_name})
                account.with_context(lang='fr_CA').write(account_map)

            except Exception:
                _logger.warning('Unable to update account %s with e3k setup. it will be ignored.' % account.code)

        # Delete the other accounts. If not possible to delete then archive.
        accounts_to_remove = AccountAccount.search([
            ('id', 'not in', accounts_to_update.ids),
            ('company_id', '=', company.id)
        ])
        accounts_to_remove.unlink_or_archive()

        # Remove account templates which not belongs to e3k chart then install the new chart
        self._update_account_template_to_not_delete()
        self.env['account.account.template'].search([('e3k_ca_chart', '=', False)]).unlink()
        chart = self.env.ref('l10n_ca.ca_en_chart_template_en', False)
        if chart:
            chart.generate_account(self.env['account.tax'], {}, ACCOUNT_CODE_DIGITS, company)

        self._update_account_to_not_delete(company)

        # Create properties
        property_values = [
            {
                'name': 'property_account_receivable_id',
                'type': 'many2one',
                'company_id': company.id,
                'fields_id': self.env.ref('account.field_res_partner__property_account_receivable_id').id,
                'value': 'account.account,%s' % self.env.ref('l10n_ca.%s_chart1151_en' % company.id).id,
            },
        ]
        self.env['ir.property'].create(property_values)

    @api.model
    def update_stock(self, company):
        self = self.with_company(company)
        default_category_cost_method = self.env.ref('stock_account.default_category_cost_method')
        if default_category_cost_method:
            default_category_cost_method.write({
                'value': 'average'
            })
        default_category_valuation = self.env.ref('stock_account.default_category_valuation')
        if default_category_valuation:
            default_category_valuation.write({
                'value': 'real_time'
            })

        account_search = self.env['account.account'].search
        Category = self.env['product.category']
        Location = self.env['stock.location']
        Category.search([]).write({
            'property_account_creditor_price_difference_categ': account_search([('code', '=', '5100'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'property_account_income_categ_id': account_search([('code', '=', '4100'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'property_account_expense_categ_id': account_search([('code', '=', '5100'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'property_stock_valuation_account_id': account_search([('code', '=', '1500'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'property_stock_account_input_categ_id': account_search([('code', '=', '1510'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'property_stock_account_output_categ_id': account_search([('code', '=', '1510'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
        })
        Location.search(['|', ('scrap_location', '=', True), ('usage', '=', 'inventory')]).write({
            'valuation_in_account_id': account_search([('code', '=', '5900'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'valuation_out_account_id': account_search([('code', '=', '5900'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
        })
        Location.search([('usage', '=', 'production')]).write({
            'valuation_in_account_id': account_search([('code', '=', '1520'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
            'valuation_out_account_id': account_search([('code', '=', '1520'), ('company_id', '=', company.id), ('deprecated', '=', False)], limit=1).id,
        })

        location_grp = self.env.ref('stock.group_stock_multi_locations')
        base_user = self.env.ref('base.group_user')
        if location_grp and base_user:
            base_user.write({
                'implied_ids': [Command.link(location_grp.id)]
            })

        # Update default properties
        IrProprerty = self.env['ir.property']
        account_1500 = self.env.ref('e3k_l10n_ca.%s_e3k_ca_chart_1500en' % company.id).id
        account_1510 = self.env.ref('e3k_l10n_ca.%s_e3k_ca_chart_1510en' % company.id).id
        property_values = [
            {
                'name': 'property_account_creditor_price_difference_categ',
                'type': 'many2one',
                'company_id': company.id,
                'fields_id': self.env.ref('purchase.field_product_category__property_account_creditor_price_difference_categ').id,
                'value': 'account.account,%s' % self.env.ref('l10n_ca.%s_chart5111_en' % company.id).id,
            },
            {
                'name': 'property_stock_valuation_account_id',
                'type': 'many2one',
                'company_id': company.id,
                'fields_id': self.env.ref('stock_account.field_product_category__property_stock_valuation_account_id').id,
                'value': account_1500,
            },
            {
                'name': 'property_stock_account_input_categ_id',
                'type': 'many2one',
                'company_id': company.id,
                'fields_id': self.env.ref('stock_account.field_product_category__property_stock_account_input_categ_id').id,
                'value': 'account.account,%s' % account_1510,
            },
            {
                'name': 'property_stock_account_output_categ_id',
                'type': 'many2one',
                'company_id': company.id,
                'fields_id': self.env.ref('stock_account.field_product_category__property_stock_account_output_categ_id').id,
                'value': 'account.account,%s' % account_1510,
            },
        ]
        IrProprerty.create(property_values)
        company.write({
            'property_stock_valuation_account_id': account_1500,
            'property_stock_account_input_categ_id': account_1510,
            'property_stock_account_output_categ_id': account_1510,
        })

    @api.model
    def update_journals(self, company):
        # All journals
        all_journals = self.env['account.journal'].search([
            ('company_id', '=', company.id),
        ])

        # Bank & Cash
        account_1103 = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', '=', '1103'),
        ], limit=1)
        if account_1103:
            journals = all_journals.filtered(lambda j: j.type in ['cash', 'bank'] and not j.suspense_account_id)
            journals.write({'suspense_account_id': account_1103.id})

        # Cash
        account_1050 = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', '=', '1050'),
        ], limit=1)
        if account_1050:
            journals = all_journals.filtered(lambda j: j.type == 'cash' and not j.default_account_id)
            journals.write({'default_account_id': account_1050.id})

        # Bank
        account_1100 = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', '=', '1100'),
        ], limit=1)
        if account_1100:
            journals = all_journals.filtered(lambda j: j.type == 'bank' and not j.default_account_id)
            journals.write({'default_account_id': account_1100.id})

        all_bank_journals = all_journals.filtered(lambda j: j.type == 'bank')
        if all_bank_journals:
            account_1101 = self.env['account.account'].search([
                ('company_id', '=', company.id),
                ('code', '=', '1101'),
            ], limit=1)
            account_1102 = self.env['account.account'].search([
                ('company_id', '=', company.id),
                ('code', '=', '1102'),
            ], limit=1)
            if account_1101:
                all_bank_journals.mapped('inbound_payment_method_line_ids').write({
                    'payment_account_id': account_1101.id
                })
            if account_1102:
                all_bank_journals.mapped('outbound_payment_method_line_ids').write({
                    'payment_account_id': account_1102.id
                })

        # Sales
        account_4100 = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', '=', '4100'),
        ], limit=1)
        if account_1103:
            journals = all_journals.filtered(lambda j: j.type == 'sale' and not j.default_account_id)
            journals.filtered(lambda j: not j.suspense_account_id).write({'suspense_account_id': account_4100.id})

        # Purchase
        account_5100 = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', '=', '5100'),
        ], limit=1)
        if account_5100:
            journals = all_journals.filtered(lambda j: j.type == 'purchase' and not j.default_account_id)
            journals.filtered(lambda j: not j.suspense_account_id).write({'suspense_account_id': account_5100.id})

        # Update journals translation
        for journal in all_journals:
            if journal.code == 'INV':
                journal.with_context(lang='fr_CA').write({'name': 'Factures Clients'})
            elif journal.code == 'BILL':
                journal.with_context(lang='fr_CA').write({'name': 'Factures Fournisseurs'})
            elif journal.code == 'MISC':
                journal.with_context(lang='fr_CA').write({'name': 'Opérations Diverses'})
            elif journal.code == 'EXCH':
                journal.with_context(lang='fr_CA').write({'name': 'Différence Taux de change'})
            elif journal.code == 'BNK1':
                journal.with_context(lang='fr_CA').write({'name': 'Compte courant canadien'})
            elif journal.code == 'CSH1':
                journal.with_context(lang='fr_CA').write({'name': 'Petite caisse'})

        # Create journal: Account N°2
        account2_accounts = self.env['account.account'].search([
            ('company_id', '=', company.id),
            ('code', 'in', ('1120', '1103', '9910', '9900', '1121', '1122'))
        ], limit=6)
        account2_journal = self.env['account.journal'].create({
            'name': 'Account N°2',
            'type': 'bank',
            'code': 'BNK2',
            'default_account_id': account2_accounts.filtered(lambda a: a.code == '1120').ids[0],
            'suspense_account_id': account2_accounts.filtered(lambda a: a.code == '1103').ids[0],
            'profit_account_id': account2_accounts.filtered(lambda a: a.code == '9910').ids[0],
            'loss_account_id': account2_accounts.filtered(lambda a: a.code == '9900').ids[0],
            'inbound_payment_method_line_ids': [Command.create({
                'name': 'Manuel',
                'payment_method_id': self.env.ref('account.account_payment_method_manual_in').id,
                'payment_account_id': account2_accounts.filtered(lambda a: a.code == '1121').ids[0],
            })],
            'outbound_payment_method_line_ids': [Command.create({
                'name': 'Manuel',
                'payment_method_id': self.env.ref('account.account_payment_method_manual_out').id,
                'payment_account_id': account2_accounts.filtered(lambda a: a.code == '1122').ids[0],
            })],
            'company_id': company.id
        })
        account2_journal.with_context(lang='fr_CA').write({'name': 'Compte no.2'})

    @api.model
    def lang_install(self, lang):
        mods = self.env['ir.module.module'].search([('state', '=', 'installed')])
        self.env['res.lang']._activate_lang(lang)
        mods._update_translations(lang, True)
        # self.env.cr.execute('ANALYZE ir_translation')

    @api.model
    def install_default_langs(self):
        self.lang_install('en_US')
        self.lang_install('fr_CA')

    @api.model
    def e3k_update_accounting_conf(self, companies=None):
        self.install_default_langs()
        # not more support in odoo 18
        # ca_chart = self.env.ref('l10n_ca.ca_en_chart_template_en')
        # if not ca_chart:
        #     return

        # if companies is None:
        #     ca_companies = self.env['res.company'].search([('chart_template_id', '=', ca_chart.id)])
        # else:
        #     ca_companies = companies.filtered(lambda c: c.chart_template_id == ca_chart)

        # for company in ca_companies:
        #     self.update_taxes(company)
        #     self.update_fiscal_positions(company)
        #     self.update_accounts(company)
        #     self.update_tax_accounts(company)
        #     self.update_journals(company)
        #     self.update_stock(company)
        #     self.create_taxes(company)
        # self.install_default_langs()

    # Override methods
    def _load(self, sale_tax_rate, purchase_tax_rate, company):
        res = super(AccountChartTemplate, self)._load(sale_tax_rate, purchase_tax_rate, company)
        self.e3k_update_accounting_conf(company)
        return res

    @api.model
    def _create_liquidity_journal_suspense_account(self, company, code_digits):
        account = super(AccountChartTemplate, self)._create_liquidity_journal_suspense_account(company, ACCOUNT_CODE_DIGITS)
        if not self.env['account.account'].search([('code', '=', '1103'), ('company_id', '=', company.id)]):
            account.with_context(lang='fr_CA').write({
                'name': 'Compte courant canadien - Compte bancaire en suspens',
                'code': '1103',
            })
        return account

import logging

from odoo.upgrade import util

logger = logging.getLogger(__name__)

def migrate(cr, version):
    logger.info(f"========================================================> Migration started")
    print(f"========================================================> Migration started")
    env = util.env(cr)

    xml_ids_to_activate = [
        "e3k_volts_industry_fsm.view_task_form2_inherited_volts",
        "e3k_volts_sale_custom.view_order_form_inherited_volts",
        "e3k_default_reports.res_config_settings_account_view_form_add_print_config",
        "e3k_default_reports.res_config_settings_sale_view_form_add_sale_terms",
        "e3k_advanced_payment.report_invoice_document_discount",
        "common_connector_library.view_connector_digest_digest_form",
        "shopify_ept.shopify_view_sales_order_filter",
        "shopify_ept.view_order_form",
        "hr_commission.res_config_settings_view_form",
        "shopify_ept.view_shopify_config_settings",
        "shopify_ept.view_export_stock_queue_line_tree",
        "studio_customization.odoo_studio_helpdesk_f9f2be77-bf9d-4ccb-979a-5fc05a543c68",
        "website_sale.payment_confirmation_status",
        "e3k_default_reports.report_sale_e3k",
        "e3k_default_reports.report_purchase_baleco",
        "e3k_default_reports.report_purchase_quotation_baleco",
        "e3k_default_reports.stock_report_delivery_aggregated_move_lines_inherit",
        "e3k_custom_cheque.cheque_report_payment_receipt_document_inherit",
        "studio_customization.odoo_studio_report_s_29c8dbac-f2dd-4066-b59c-b5aa3a044857",
    ]
    view_ids_to_deactivate = [
        4304,
        4261
    ]
    automation_xml_ids_to_activate = [
        "studio_customization.activity_reminder_so_5106098f-b15c-4849-bea9-a949ab4de556",
        "studio_customization.activity_reminder_so_e526467b-c7d4-408c-b3c0-64402b3e08cb",
        "studio_customization.po_approval_sebastie_94025bba-d3bb-413a-9e43-bd23516e40d6",
        "studio_customization.date_next_maintenanc_fc80ef28-0677-4bf7-a49f-cacdb8e38216",
        "studio_customization.test_product_qty_not_da6c758d-e1c8-4bf1-8128-2f8a5dd0a92d",
        "studio_customization.test_product_qty1_no_4663b998-144e-42c9-953c-59e9dd7c5958",
        "studio_customization.test_product_qty2_no_cfcdd5dc-2820-4d08-bf4d-95128ee66c51",
        "studio_customization.automatic_po_created_4188ad90-aa69-4569-b58e-095d655d3eef",
        "studio_customization.email_to_sebastien_w_b2e339fc-1c16-47b1-8cf9-93da434aa8b3"
    ]
    system_parameters_xml_id = [
        "base.default_template_user_config",
    ]

    for xmlid in system_parameters_xml_id:
        try:
            system_parameters_id = util.ref(cr, xmlid)
            if system_parameters_id:
                system_parameters = env["ir.config_parameter"].browse(system_parameters_id)
                if system_parameters.exists():
                    system_parameters.write({"value": 52})
            else:
                logger.warning(f"System parameters ID not found: {xmlid}")
        except Exception as e:
            logger.error(f"Failed to system parameters {xmlid}: {e}")

    crm_stage_xml_id = [
        "crm.stage_lead2",
    ]

    for xmlid in crm_stage_xml_id:
        try:
            crm_stage_id = util.ref(cr, xmlid)
            if crm_stage_id:
                crm_stage = env["crm.stage"].browse(crm_stage_id)
                if crm_stage.exists():
                    crm_stage.write({"sequence": 100})
            else:
                logger.warning(f"CRM stage ID not found: {xmlid}")
        except Exception as e:
            logger.error(f"Failed to sequence {xmlid}: {e}")

    #Activating the views
    activated = []
    for xmlid in xml_ids_to_activate:
        try:
            view_id = util.ref(cr, xmlid)
            if view_id:
                view = env["ir.ui.view"].browse(view_id)


                if view.exists():

                    view.write({"active": True})
                    activated.append(xmlid)
            else:
                logger.warning(f"XML ID not found: {xmlid}")
        except Exception as e:
            logger.error(f"Failed to activate {xmlid}: {e}")


    #Deactivating the views
    for vid in view_ids_to_deactivate:
        try:
            view = env["ir.ui.view"].browse(vid)
            if view.exists():
                view.write({"active": False})
                logger.info(f"Deactivated view ID {vid}")
            else:
                logger.warning(f"View ID not found: {vid}")
        except Exception as e:
            logger.error(f"Failed to deactivate view ID {vid}: {e}")

    #activating the automation rules
    for xmlid in automation_xml_ids_to_activate:
        try:
            automation_id = util.ref(cr, xmlid)
            if automation_id:
                automation = env["base.automation"].browse(automation_id)
                if automation.exists():
                    automation.write({"active": True})
                    logger.info(f"Activated automation rule {xmlid}")
            else:
                logger.warning(f"Automation XML ID not found: {xmlid}")
        except Exception as e:
            logger.error(f"Failed to activate automation {xmlid}: {e}")

    logger.info("========== Migration finished ==========")

    logger.info(f"Activated views: {activated}")


# import logging
# from odoo.upgrade import util
#
# _logger = logging.getLogger(__name__)
#
#
# def migrate(cr, version):
#     env = util.env(cr)
#
#     _logger.info("=======================> Migration started")

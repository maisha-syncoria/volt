# -*- coding: utf-8 -*-

from odoo import models, fields


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    def _get_aggregated_product_quantities(self, **kwargs):
        """Returns dictionary of products and corresponding values of interest + hs_code

        Unfortunately because we are working with aggregated data, we have to loop through the
        aggregation to add more values to each datum. This extension adds on the hs_code value.

        returns: dictionary {same_key_as_super: {same_values_as_super, hs_code}, ...}
        """
        aggregated_move_lines = super()._get_aggregated_product_quantities(**kwargs)
        for aggregated_move_line in aggregated_move_lines:
            customer_code = aggregated_move_lines[aggregated_move_line]['product'].customer_code
            name_product = aggregated_move_lines[aggregated_move_line]['product'].name
            aggregated_move_lines[aggregated_move_line]['customer_code'] = customer_code
            aggregated_move_lines[aggregated_move_line]['name_product'] = name_product
        return aggregated_move_lines


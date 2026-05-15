# -*- coding: utf-8 -*-
from datetime import timedelta, datetime

from odoo import models, api, fields
from odoo.exceptions import UserError


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    last_price_update = fields.Datetime(string="Last update date")

    @api.model
    def write(self, vals):
        res = super().write(vals)
        day_date = fields.Datetime.now() - timedelta(days=30)
        price_unit = self.env['sale.order'].search([('order_line.product_template_id.id', '=', self.id), ('state', '=', 'sale'),
                                           ('date_order', '>=', day_date)]).mapped('order_line.price_unit')
        average = (sum(price_unit) / len(price_unit))
        price = (average * 80) / 100
        if 'list_price' in vals:
            if price >= vals['list_price']:
                raise UserError("cannot able to change price")
            else:
                self.write({'last_price_update': datetime.now()})
        return res

    @api.onchange('list_price')
    def list_price_change(self):
        if not self.env.user.has_group('base.group_system'):
            raise UserError("you cannot change price")


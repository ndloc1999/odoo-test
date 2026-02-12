from odoo import models, fields

class People(models.Model):
    _name = 'people'
    _description = 'People Model'

    name = fields.Char(string='Name', required=True)
    age = fields.Integer(string='Age')
    gender = fields.Selection([('male', 'Male'), ('female', 'Female')], string='Gender', default='male')
    day_of_birth = fields.Date(string='Date of Birth')
    phone_number = fields.Char(string='Phone Number')
    email = fields.Char(string='Email')
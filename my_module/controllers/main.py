from odoo import http
from odoo.http import request
import werkzeug

class MyModuleController(http.Controller):
    @http.route('/mymodule/hello', auth='public')
    def hello(self):
        return "Hello, Odoo!"
    
    @http.route('/mymodule/<int:id>', auth='public')
    def id_changed(self, id):
        return f"ID changed to {id}"
    
    @http.route('/mymodule/google', auth='public')
    def google(self):
        return werkzeug.utils.redirect('https://www.google.com')
    
    @http.route('/mymodule/create', auth='public', type='http')
    def create_record(self):
        new_record = request.env['people'].sudo().create({
            'name': 'Anna',
            'age': 30,
        })
        return f"Created record with ID: {new_record.id} with name: {new_record.name} and age: {new_record.age}"
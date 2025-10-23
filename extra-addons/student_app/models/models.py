# from odoo import models, fields, api


# class student_app(models.Model):
#     _name = 'student_app.student_app'
#     _description = 'student_app.student_app'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100


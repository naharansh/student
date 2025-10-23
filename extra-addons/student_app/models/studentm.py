from odoo import models, fields
class Student(models.Model) :
    _name="student.student"
    _description='Student Information'
    name=fields.Char(string='Name',requierd=True)
    age=fields.Char(string='age',required=True)
    grade=fields.Selection([('A','a'),('B','b'),('C','c')],string='Grade')
    email=fields.Char(string='Email')
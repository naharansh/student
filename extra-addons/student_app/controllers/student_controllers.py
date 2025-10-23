from odoo import http
from odoo.http import Response,request
import json
class StudentController(http.Controller):
    # insert the data into the database
    @http.route('/students', type='http', auth='public', methods=['POST'], csrf=False)
    def create_student(self, **kwargs):
        try:
            # Read JSON data manually (since type='http')
            data = json.loads(request.httprequest.data.decode())
            print(data)
            new_student = request.env['student.student'].sudo().create({
                'name': data.get('name'),
                'age': data.get('age'),
                'grade': data.get('grade'),
                'email': data.get('email'),
            })
            print(new_student)
            return Response(
                json.dumps({'message': 'Student created', 'id': new_student.id}),
                content_type='application/json',
                status=200
            )
        except Exception as e:
            return Response(
                json.dumps({'error': str(e)}),
                content_type='application/json',
                status=400
            )
        #find all data from the database
    @http.route('/student', type='http',auth='public',method=['GET'],csrf=False)
    def list_student(self,**kwargs):
        try:
            students=request.env['student.student'].sudo().search([])
            data=[]
            for s in students:
                data.append({
                    'id':s.id,
                    'name':s.name,
                    'age':s.age,
                    'grade':s.grade,
                    'email':s.email
                })
            return Response(json.dumps(data), content_type='application/json',status=200)
        except Exception as e :
             return Response(
                json.dumps({'error': str(e)}),
                content_type='application/json',
                status=400
            )
        #findt the data by the id
    @http.route('/student/<int:student_id>',type='http',auth='public',method=['GET'],csrf=False)
    def Student_list(self,student_id,**kwargs):
        try :
            students=request.env['student.student'].sudo().browse(student_id)
            if not students.exists():
                return Response(json.dumps({'error':'Students not found'}),status=404,content_type='application/json')     
            data={
                'id':students.id,
                'name':students.name,
                'age':students.age,
                'grade':students.grade,
                'email':students.email
            }
            return Response(json.dumps(data),content_type='application/json')
        except Exception as e :
            return Response(str(e),content_type='application/json',status=400)
        # delete the data from the database
    @http.route('/removeStudent/<int:student_id>',type='http',auth='public',method=['DELETE'],csrf=False)
    def Delete_student(self,student_id,**kwargs) :
        try :
            students=request.env['student.student'].sudo().browse(student_id)
            if not students.exists():
                return Response(json.dumps({'error':'student does not found'}),status=400,content_type='application/json')
            students.unlink()
            return Response(json.dumps({'message':'student deleted'}),content_type='application/json',status=200)
        except Exception as e:
            return Response(str(e),content_type='application/json',status=400)
    # update the data from the database
    @http.route('/updateStudent/<int:student_id>',type='http',auth='public',method=['PUT'],csrf=False)
    def Update_student(self,student_id,**kwargs):
         try:
            
            vals = json.loads(request.httprequest.data.decode())
            student = request.env['student.student'].sudo().browse(student_id)
            if not student.exists():
                return Response(
                    json.dumps({'error': 'Student not found'}),
                    status=404,
                    content_type='application/json'
                )
            student.write({
                'name': vals.get('name', student.name),
                'age': vals.get('age', student.age),
                'grade': vals.get('grade', student.grade),
                'email': vals.get('email', student.email),
            })
            return Response(
                json.dumps({'message': 'Student updated'}),
                status=200,
                content_type='application/json'
            )

         except Exception as e:
              return Response(
                 json.dumps({'error': str(e)}),
                  status=400,
                   content_type='application/json'
             )

from django.shortcuts import render
from .serializer import EmployeeSerializer
from rest_framework.parsers import JSONParser
from rest_framework.renderers import JSONRenderer
import io
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Employee
from django.http import JsonResponse
# Create your views here.



#class based apiview
from rest_framework.views import APIView 
from rest_framework import status


class EmployeeAPIView(APIView):
     def get(self,request,*args,**kwargs):
         if kwargs:
             pk=kwargs['pk']
             try:
                 obj=Employee.objects.get(pk=pk)
             except Employee.DoesNotExist:
                 msg={
                     'error':'employee not found'
                 }
                 return Response(msg,status=status.HTTP_404_NOT_FOUND)
             serializer=EmployeeSerializer(obj)
             return Response(serializer.data,status=status.HTTP_200_OK)
                 
         qs=Employee.objects.all()
         serializer=EmployeeSerializer(qs,many=True)
         return Response(serializer.data,status=status.HTTP_200_OK)
     
     def post(self,request,*args,**kwargs):
         serializer = EmployeeSerializer(data=request.data)
         if serializer.is_valid():
             serializer.save()
             msg={
                 'id':serializer.instance.id,
                 'ename':serializer.instance.ename,
                 'job':serializer.instance.job,
                 'sal':serializer.instance.sal,
                 'success':'employee created'

             }
             return Response(msg,status=status.HTTP_201_CREATED)
         return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
     
     def put(self,request,*args,**kwargs):
         if kwargs:
             pk = kwargs['pk']
             try:
                 obj = Employee.objects.get(pk=pk)
             except Employee.DoesNotExist:
                 msg={
                     'error':'employee not found'
                 }
                 return Response(msg,status=status.HTTP_404_NOT_FOUND)
             serializer = EmployeeSerializer(obj,data=request.data)
             if serializer.is_valid():
                 serializer.save()
                 msg={
                 'id':serializer.instance.id,
                 'ename':serializer.instance.ename,
                 'job':serializer.instance.job,
                 'sal':serializer.instance.sal,
                 'success':'employee updated'

                }
                 return Response(msg,status=status.HTTP_200_OK)
             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
         else:
             msg={
                 'error':'employee id requeried'
             }
             return Response(msg,status=status.HTTP_404_NOT_FOUND)
         


     def patch(self,request,*args,**kwargs):
         if kwargs:
             pk = kwargs['pk']
             try:
                 obj = Employee.objects.get(pk=pk)
             except Employee.DoesNotExist:
                 msg={
                     'error':'employee not found'
                 }
                 return Response(msg,status=status.HTTP_404_NOT_FOUND)
             serializer = EmployeeSerializer(obj,data=request.data,partial=True)
             if serializer.is_valid():
                 serializer.save()
                 msg={
                 'id':serializer.instance.id,
                 'ename':serializer.instance.ename,
                 'job':serializer.instance.job,
                 'sal':serializer.instance.sal,
                 'success':'employee updated'

                }
                 return Response(msg,status=status.HTTP_200_OK)
             return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
         else:
             msg={
                 'error':'employee id requeried'
             }
             return Response(msg,status=status.HTTP_404_NOT_FOUND)
         

     def delete(self,request,*args,**kwargs):
         if kwargs:
             pk = kwargs['pk']
             try:
                 obj = Employee.objects.get(pk=pk)
             except Employee.DoesNotExist:
                 msg={
                     'error':'employee not found'
                 }
                 return Response(msg,status=status.HTTP_404_NOT_FOUND)
             obj.delete()
             msg = {
                 'msg':'employee deleted successfully'
             }
             return Response(msg,status=status.HTTP_204_NO_CONTENT)
         



# @api_view(['GET','POST','PUT','PATCH','DELETE'])
# def employee_apiview(request,*args,**kwargs):
#     if request.method=='GET':
#         if kwargs:
#           pk =   kwargs['pk']
#           try:
#               obj=Employee.objects.get(pk=pk)
#           except Employee.DoesNotExist:
#               msg={
#                   'error':'employee not found'
#               }
#               return Response(msg)
#         qs=Employee.objects.all()
#         serializer=EmployeeSerializer(qs,many=True)
#         return Response(serializer.data)
    
    
#     elif request.method=='POST':
#         # json_data = request.body
#         # stream = io.BytesIO(json_data)
#         # parsed_data=JSONParser().parse(stream)
#         parsed_data=request.data
#         serializer =EmployeeSerializer(data=parsed_data)
#         if serializer.is_valid():
#             serializer.save()
#             msg={
#                 'id':serializer.data['id'],
#                 'ename':serializer.data['ename'],
#                 'job':serializer.data['job'],
#                 'sal':serializer.data['sal'],
#                 'success':'employee added'
#             }
#             return Response(msg)
#         return Response(serializer.errors)
    

#     elif request.method == 'PUT':
#         pk =   kwargs['pk']
#         try:
#             emp = Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             msg={
#                'error': 'Employee not found'
#             }
#             return Response(msg)
#         parsed_data=request.data
#         serializer = EmployeeSerializer(emp, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             msg = {
#                 'id': serializer.data['id'],
#                 'ename': serializer.data['ename'],
#                 'job': serializer.data['job'],
#                 'sal': serializer.data['sal'],
#                 'success': 'employee updated'
#             }
#             return Response(msg)
#         return Response(serializer.errors)
    

#     elif request.method == 'PATCH':
#         pk=   kwargs['pk']
#         try:
#             emp = Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             msg={
#                'error': 'Employee not found'
#             }
#             return Response(msg)
#         parsed_data=request.data
#         serializer = EmployeeSerializer(emp, data=request.data, partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response({'success': 'employee partially updated', 'data': serializer.data})
#         return Response(serializer.errors)
    

#     elif request.method == 'DELETE':
#         pk= kwargs['pk']
#         try:
#             emp = Employee.objects.get(pk=pk)
#         except Employee.DoesNotExist:
#             msg={
#                'error': 'Employee not found'
#             }
#             return Response(msg)
#         emp.delete()
#     msg={
#        "success":"employee delete"
#     }
#     return Response(msg)




    

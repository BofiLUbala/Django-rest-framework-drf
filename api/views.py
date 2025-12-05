from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
from DjangoRestApi.models import Student
from .serializers import EmployeeSerializer, StudentSerializer
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_400_BAD_REQUEST,HTTP_404_NOT_FOUND,HTTP_204_NO_CONTENT,HTTP_201_CREATED
from rest_framework.decorators import api_view
from rest_framework import generics, mixins
from rest_framework import viewsets
from Blog.models import Blog,Comment
from Blog.serialization import BlogSerializer,CommentSerializer
from .pagination import CustomPagination
from.filter import BlogFIlter
from rest_framework.filters import SearchFilter
from .filter  import CommentFilter




# Create your views here.
@api_view(['GET','POST'])
def stendentViews(request):
    if request.method == 'GET':
        students=Student.objects.all()
        serializer=StudentSerializer(students, many=True)
        return Response(serializer.data,status=HTTP_200_OK)
    elif request.method == 'POST':
        serializer=StudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            print(serializer.data)
            return Response(serializer.data,status=HTTP_200_OK)
        return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)
    
# getting the student details based on primary key
@api_view(['GET','PUT','DELETE'])
def studentViewsDetail(request,pk):
    try:
        student=Student.objects.get(pk=pk)
    
    except Student.DoesNotExist:
        return Response(status=HTTP_404_NOT_FOUND)

        
    if request.method=='GET':
        serializer=StudentSerializer(student)
        return Response(serializer.data,status=HTTP_200_OK)
    
    elif request.method=='PUT':
        serializer=StudentSerializer(student,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=HTTP_200_OK)
        else:
            return Response(serializer.errors,status=HTTP_400_BAD_REQUEST)
    elif request.method=='DELETE':
        student.delete()
        return Response(status=HTTP_204_NO_CONTENT)

## class based views for Employee model
from rest_framework.views import APIView
'''this class inherite class APIView 
this APIView checks automatically for the request method(GET,POST,PUT,DELETE) instead of using @api_view decorator and if condtions'''

from employees.models import Employee


class employeeViews(APIView):
    ## crete a function for REST API METHOD
    def get(self, request):
        employess=Employee.objects.all()
        serializers=EmployeeSerializer(employess, many=True)
        return Response(serializers.data,status=HTTP_200_OK)

    def post(self, request):
        serilizers=EmployeeSerializer(data=request.data)
        if serilizers.is_valid():
            serilizers.save()
            return Response(serilizers.data,status=HTTP_200_OK  )
        return Response(serilizers.errors,status=HTTP_400_BAD_REQUEST)
    
class employeeViewsDetail(APIView):
    def get(self,request,pk):
        try:
            employee=Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=HTTP_404_NOT_FOUND)
        serializers=EmployeeSerializer(employee)
        return Response(serializers.data,status=HTTP_200_OK)
    def put(self,request,pk):
        ## raise the exception a particular data is not found
        try:
            employee=Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=HTTP_404_NOT_FOUND)
        ## convert the data into serializer/json fromat
        serializers=EmployeeSerializer(employee,data=request.data)
        if serializers.is_valid():
            serializers.save()
            return Response(serializers.data,status=HTTP_200_OK)    
        return Response(serializers.errors,status=HTTP_404_NOT_FOUND)
    def delete(self,request,pk):
        try:
            employee=Employee.objects.get(pk=pk)
        except Employee.DoesNotExist:
            return Response(status=HTTP_404_NOT_FOUND)
        employee.delete()
        return Response(status=HTTP_204_NO_CONTENT)


## Employee class based views using generics and mixins
class EmployeeMixinView(mixins.ListModelMixin,mixins.CreateModelMixin,generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    def get(self,request):
        return self.list(request)
    
    
    ## here we don't take care of request method becasue CreateModelMixin already take care of it and mixin
    def post(self,request):
        return self.create(request) 
    
class EmployeeMixinViewDetail(mixins.RetrieveModelMixin,mixins.UpdateModelMixin,
                             mixins.DestroyModelMixin,
                             generics.GenericAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    
    def get(self,request,pk):
        return self.retrieve(request,pk)
    
    def put(self,request,pk):
        return self.update(request,pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk)
## weare going to use Genetics


## here we are list all value from data base, ListApiview fetch data from db. CreateAPIViw post form
class EmployeeGnetic(generics.ListAPIView,generics.CreateAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer

## combine both retrieve and post
class listCreateApiView(generics.ListCreateAPIView):
    queryset=Employee.objects.all()
    
    serializer_class=EmployeeSerializer
   ## based using pk (primary key) 
class GenricsEmployeDetail(generics.RetrieveAPIView,generics.UpdateAPIView,generics.DestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_field='pk'

## combine all generics views together
class genericsCobineEmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmployeeSerializer
    lookup_filed='pk'


class EmployeeViewSet(viewsets.ViewSet):
    """
    Custom ViewSet for Employee with manual CRUD operations
    """
    def list(self, request):
        queryset = Employee.objects.all()
        serializer = EmployeeSerializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):  # Fixed: lowercase 'create'
        serializer = EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=HTTP_201_CREATED)  # Fixed: 201 for creation
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)  # Fixed: .errors not .error
    
    def retrieve(self, request, pk=None):  # Fixed: spelling and logic
        emp = get_object_or_404(Employee, pk=pk)  # Fixed: correct usage
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data, status=HTTP_200_OK)
    
    def update(self, request, pk):  # Fixed: spacing
        emp = get_object_or_404(Employee, pk=pk)  # Fixed: correct usage
        serializer = EmployeeSerializer(emp, data=request.data)  # Fixed: emp not emp.data
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)  # Fixed: return .data
        return Response(serializer.errors, status=HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, pk):  # Fixed: method name should be 'destroy' for ViewSet
        emp = get_object_or_404(Employee, pk=pk)
        emp.delete()
        return Response(status=HTTP_204_NO_CONTENT)


# class EmployeeModelViewset(viewsets.ModelViewSet):
#     """
#     ModelViewSet provides all CRUD operations automatically
#     """
#     queryset = Employee.objects.all()
#     serializer_class = EmployeeSerializer  
#     ## we get pagination
#     pagination_class=CustomPagination
class EmployeeModelViewset(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    pagination_class=CustomPagination
    
class BlogView(generics.ListCreateAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    filterset_class=BlogFIlter
    
    
    
class CommentView(generics.ListCreateAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    filterset_class=CommentFilter
    filter_backends=[SearchFilter]
    search_fields=['comment']

class CommentDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Comment.objects.all()
    serializer_class=CommentSerializer
    lookup_field='pk'

class BlogDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset=Blog.objects.all()
    serializer_class=BlogSerializer
    lookup_field='pk'


    
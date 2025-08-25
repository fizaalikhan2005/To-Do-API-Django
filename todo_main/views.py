from django.shortcuts import render
from .serializer import TaskSerializer
from rest_framework.decorators import api_view
from .models import Task
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import mixins
from rest_framework import generics
# Create your views here.

#Function Based View
"""
#display all tasks and create new task
@api_view(['Get', 'POST'])
def Tasks(request):
    tasks = Task.objects.all()
    if request.method == 'GET': #display all tasks
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status= status.HTTP_200_OK)
    elif request.method == 'POST': #create new task
        serializer = TaskSerializer(data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#completed tasks
@api_view(['GET'])
def Completed_Tasks(request):
    tasks= Task.objects.filter(is_completed='True')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

#uncompleted tasks
@api_view(['GET'])
def Uncompleted_Tasks(request):
    tasks= Task.objects.filter(is_completed='False')
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)

#single task(view,update,delete)
@api_view(['GET','PUT','DELETE'])
def task_detail(request, pk):
    try:
        tasks = Task.objects.get(pk=pk)
    except Task.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':  # display single task
        serializer = TaskSerializer(tasks)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method =='PUT': #update task
        serializer = TaskSerializer(tasks, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE': #delete task
        tasks.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""

#class based views
"""
#display and create new tasks
class tasks(APIView):
    def get(self,request): #display all tasks
        tasks = Task.objects.all()
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status= status.HTTP_200_OK)
    
    def post(self,request): #create new task
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#display completed tasks
class Completed_Tasks(APIView):
    def get(self, request):
        tasks = Task.objects.filter(is_completed='True')
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status= status.HTTP_200_OK)
    
#display completed tasks
class Uncompleted_Tasks(APIView):
    def get(self, request):
        tasks = Task.objects.filter(is_completed='False')
        serializer = TaskSerializer(tasks, many=True)
        return Response(serializer.data, status= status.HTTP_200_OK)
    
#display,update,delete single task
class task_detail(APIView):
    def get_task(self,pk): #will fetch the task using pk
        try:
            task=Task.objects.get(pk=pk)
            return task
        except Task.DoesNotExist:
            return Response(status=status.HTTP_400_BAD_REQUEST)
    
    def get(self,request,pk): #display single task
        task=self.get_task(pk)
        serializer = TaskSerializer(task)
        return Response(serializer.data, status= status.HTTP_200_OK)
    
    def put(self,request,pk): #update task
        task=self.get_task(pk)
        serializer = TaskSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,pk): #delete task
        task = self.get_task(pk)
        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
"""

#mixins
"""  
#display and create new tasks
class tasks(mixins.ListModelMixin,mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Task.objects.all()
    serializer_class =TaskSerializer
    
    def get(self,request): #display all tasks
        return self.list(request)
    
    def post(self,request): #create new tasks
        return self.create(request)
    
#display Completed Tasks
class Completed_Tasks(mixins.ListModelMixin, generics.GenericAPIView):
    queryset = Task.objects.filter(is_completed=True)
    serializer_class = TaskSerializer
    
    def get(self, request):
        return self.list(request)
    
#display Uncompleted Tasks
class Uncompleted_Tasks(mixins.ListModelMixin, generics.GenericAPIView):
    queryset = Task.objects.filter(is_completed=False)
    serializer_class = TaskSerializer
    
    def get(self, request):
        return self.list(request)

#Display,Update,Delete Single Task
class task_detail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    
    def get(self,request, *args, **kwargs): #display single task
        return self.retrieve(request, *args, **kwargs)
    
    def put(self,request, *args, **kwargs): #update task
        return self.update(request, *args, **kwargs)
    
    def delete(self,request, *args, **kwargs): #delete task
        return self.destroy(request, *args, **kwargs)
"""  

#generic based view

#display and create new tasks
class tasks(generics.ListCreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

#display completed Tasks
class Completed_Tasks(generics.ListAPIView):
    queryset = Task.objects.filter(is_completed=True)   
    serializer_class = TaskSerializer 
    
#display uncompleted Tasks
class Uncompleted_Tasks(generics.ListAPIView):
    queryset = Task.objects.filter(is_completed=False)   
    serializer_class = TaskSerializer 

#Display,Update,Delete single task
class task_detail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    lookup_field = 'pk'
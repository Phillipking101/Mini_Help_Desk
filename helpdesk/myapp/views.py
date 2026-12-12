from django.shortcuts import render, redirect

from .models import TaskDetail
from .forms import LoginForm, RegisterForm, TaskDetailForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Get tickets according to the logged-in user's role
def get_user_tasks(request):
    if request.user.is_staff:
        return TaskDetail.objects.all()

    return TaskDetail.objects.filter(TASK_CREATED_BY=str(request.user))

# Create your views here.
def Basepage(request):
    if request.user.is_authenticated:
        TaskData= get_user_tasks(request)
        return render(request, 'Base.html', {'TaskData': TaskData})

    else:
        messages.error(request, "You need to be logged in to access the page.")
    return redirect('login')

#LOGIN VIEW
def LoginView(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "Login successful.")
                return redirect('base')

            else:
                messages.error(request, "Invalid username or password.")    
                return render(request, 'Login.html', {'form': form})

    else:
        form = LoginForm()
        return render(request, 'Login.html', {'form': form})

#LOGOUT VIEW
def LogoutView(request):
    logout(request)
    messages.success(request, "Logout Successful.")
    return redirect('login')

#REGISTER VIEW
def RegisterView(request):
     if request.method == 'POST':
            form = RegisterForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, "Registration successful")
                return redirect('login')
            else:
                messages.error(request, "Registration failed. Please enter the correct data")
                return redirect('register')
     else:
        form = RegisterForm()
        return render(request, 'Register.html', {'form': form})

#TASK DETAILS VIEW
def TaskDetails(request):
    if request.user.is_authenticated:
        if request.method == 'POST':
            form = TaskDetailForm(request.POST)
            if form.is_valid():
                Task=form.save(commit=False)
                Task.TASK_CREATED_BY = request.user
                Task.save()
                messages.success(request, "Task created successfully.")
                return redirect('base')
        else:
            form = TaskDetailForm()
            return render(request, 'TaskDetail.html', {'form': form})

    else:
        messages.error(request, "You need to be logged in to create a task.")
        return redirect('login')

#TASK INFO VIEW
def TaskInfo(request, pk):
    if request.user.is_authenticated:
        task = TaskDetail.objects.get(id=pk)
        return render(request, 'TaskInfo.html', {'task': task})
    else:
        messages.error(request, "You need to be logged in to view task details.")
        return redirect('login')


#UPDATE TASK VIEW
def UpdateTask(request, pk):
    if request.user.is_authenticated:
        task = TaskDetail.objects.get(id=pk)
        if request.method == 'POST':
            form = TaskDetailForm(request.POST, instance=task)
            if form.is_valid():
                form.save()
                messages.success(request, "Task updated successfully.")
                return redirect('base')
            return render(request, 'UpdateTask.html', {'form': form})
        else:
            form = TaskDetailForm(instance=task)
            return render(request, 'UpdateTask.html', {'form': form})
    else:
        messages.error(request, "You need to be logged in to update a task.")
        return redirect('login')

#DELETE TASK VIEW
def DeleteTask(request, pk):
    if request.user.is_authenticated:
        task = TaskDetail.objects.get(id=pk)
        task.delete()
        messages.success(request, "Task deleted successfully.")
        return redirect('base')
    else:
        messages.error(request, "You need to be logged in to delete a task.")
        return redirect('login')
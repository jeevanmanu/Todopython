from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo

# Display and Add Todo
def home(request):

    if request.method == "POST":

        title = request.POST.get('title')
        description = request.POST.get('description')

        Todo.objects.create(
            title=title,
            description=description
        )

        return redirect('home')

    todos = Todo.objects.all().order_by('-id')

    return render(request, 'index.html', {'todos': todos})


# Edit Todo
def edit_todo(request, id):

    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":

        todo.title = request.POST.get('title')
        todo.description = request.POST.get('description')

        todo.save()

        return redirect('home')

    return render(request, 'index.html', {
        'todos': Todo.objects.all(),
        'edit_todo': todo
    })


# Delete Todo
def delete_todo(request, id):

    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":
        todo.delete()

    return redirect('home')


# Complete Todo
def complete_todo(request, id):

    todo = get_object_or_404(Todo, id=id)

    if request.method == "POST":
        todo.completed = not todo.completed
        todo.save()

    return redirect('home')
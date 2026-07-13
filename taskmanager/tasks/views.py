from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from .models import Task, Category
from django.shortcuts import get_object_or_404
def home(request):
    return HttpResponse("Hello from Django!") 



def task_list(request):
    """
    Display all tasks in HTML page.
    Retrieves tasks from database and passes to template.
    """
    tasks = Task.objects.all().order_by('-created_at')
    
    context = {
        'tasks': tasks,
        'total_count': tasks.count(),
        'completed_count': tasks.filter(completed=True).count(),
    }
    
    return render(request, 'tasks/task_list.html', context)

def task_detail(request, task_id):
    """Return specific task or 404"""

    task = get_object_or_404(Task, id=task_id)

    return JsonResponse({
        'id': task.id,
        'title': task.title,
        'description': task.description,
        'completed': task.completed,
        'category': {
            'id': task.category.id,
            'name': task.category.name
        } if task.category else None,
        'created_at': task.created_at.isoformat(),
    })


#SEARCH VIEW

def task_search(request):
    """Search and filter tasks"""

    tasks = Task.objects.all()

    # Filter by status
    status = request.GET.get('status')
    if status == 'completed':
        tasks = tasks.filter(completed=True)
    elif status == 'pending':
        tasks = tasks.filter(completed=False)

    # Search in title
    search = request.GET.get('search')
    if search:
        tasks = tasks.filter(title__icontains=search)

    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        tasks = tasks.filter(category_id=category_id)

    # Order and serialize
    tasks = tasks.order_by('-created_at')
    task_data = [{'id': t.id, 'title': t.title} for t in tasks]

    return JsonResponse({
        'tasks': task_data,
        'count': len(task_data)
    })


#request Object information
def home(request):
   info = f"""
   <h1>Request Information</h1>
   <p>Method: {request.method}</p>
   <p>Path: {request.path}</p>
   <p>User Agent: {request.META.get('HTTP_USER_AGENT', 'Unknown')}</p>
   """
   return HttpResponse(info)




def api_example(request):
    if request.method == 'GET':
        return JsonResponse({"message": "This is a GET request"})
    elif request.method == 'POST':
        return JsonResponse({"message": "This is a POST request"})
    else:
        return JsonResponse({"error": "Method not allowed"}, status=405)
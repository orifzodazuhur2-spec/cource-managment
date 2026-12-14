from django.shortcuts import render, redirect, get_object_or_404
from .models import Course, Category


def course_list(request):
    courses = Course.objects.all()

    return render(request, 'course/course_list.html', {'courses': courses})


def course_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        Course.objects.create(
            name=request.POST.get('name'),
            price=request.POST.get('price'),
            category_id=request.POST.get('category_id'),
            photo=request.FILES.get('photo'),
        )
        return redirect('course_list')

    return render(request, 'course/course_create.html', {'categories': categories})


def course_update(request, pk):
    categories = Category.objects.all()
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.name = request.POST.get('name')
        course.price = request.POST.get('price')
        course.category_id = request.POST.get('category_id')
        if request.FILES.get('photo'):
            course.photo = request.FILES.get('photo')
        course.save()
        return redirect('course_list')

    return render(request, 'course/course_update.html', {'categories': categories, 'course': course})


def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        return redirect('course_list')

    return redirect('course_list')

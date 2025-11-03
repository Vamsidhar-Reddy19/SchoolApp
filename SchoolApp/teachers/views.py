from django.shortcuts import render, redirect
from .models import Teacher
from django.contrib import messages

# Create your views here.

def view_teachers(request):
    teachers = Teacher.objects.all()
    context = {'teachers': teachers}

    return render(request, 'teachers/view_teachers.html', context)


def add_teacher(request):
    if request.method == 'POST':
        name = request.POST['name']
        subject = request.POST['subject']
        email = request.POST['email']
        phone = request.POST['phone']
        address = request.POST['address']
        hire_date = request.POST['hire_date']

        # Create a new Teacher object
        Teacher.objects.create(
            name=name,
            subject=subject,
            email=email,
            phone=phone,
            address=address,
            hire_date=hire_date
        )
        messages.success(request, 'Teacher added successfully!')
        return redirect('view_teachers')  # Redirect to the teachers list

    return render(request, 'view_teachers.html')

def edit_teacher(request, teacher_id):
    teacher = Teacher.objects.get(id=teacher_id)

    if request.method == 'POST':
        teacher.name = request.POST['name']
        teacher.subject = request.POST['subject']
        teacher.email = request.POST['email']
        teacher.phone = request.POST['phone']
        teacher.address = request.POST['address']
        teacher.hire_date = request.POST['hire_date']
        teacher.save()
        messages.success(request, 'Teacher updated successfully!')
        return redirect('view_teachers')

    context = {'teacher': teacher}
    return render(request, 'teachers/edit_teacher.html', context)


    
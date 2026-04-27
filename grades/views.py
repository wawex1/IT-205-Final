from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import GradeRecord
from .forms import GradeRecordForm
from subjects.models import Subject
from students.models import Student
from django.core.paginator import Paginator

@login_required
def grade_list(request):
    # Get all subjects that have enrolled students
    subjects = Subject.objects.filter(graderecord__isnull=False).distinct()
    paginator = Paginator(subjects, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'grades/grade_list.html', {'page_obj': page_obj})

@login_required
def subject_students(request, subject_pk):
    # Get all students enrolled in a subject
    subject = get_object_or_404(Subject, pk=subject_pk)
    enrolled_records = GradeRecord.objects.filter(subject=subject).select_related('student')
    paginator = Paginator(enrolled_records, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'grades/subject_students.html', {
        'subject': subject,
        'page_obj': page_obj,
    })

@login_required
def grade_detail(request, pk):
    grade = get_object_or_404(GradeRecord, pk=pk)
    return render(request, 'grades/grade_detail.html', {'grade': grade})

@login_required
def grade_create(request):
    if request.method == 'POST':
        form = GradeRecordForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('grade_list')
    else:
        form = GradeRecordForm()
    return render(request, 'grades/grade_form.html', {'form': form})

@login_required
def grade_update(request, pk):
    grade = get_object_or_404(GradeRecord, pk=pk)
    if request.method == 'POST':
        form = GradeRecordForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            return redirect('subject_students', subject_pk=grade.subject.pk)
    else:
        form = GradeRecordForm(instance=grade)
    return render(request, 'grades/grade_form.html', {'form': form, 'grade': grade})

@login_required
def grade_delete(request, pk):
    grade = get_object_or_404(GradeRecord, pk=pk)
    subject_pk = grade.subject.pk
    if request.method == 'POST':
        grade.delete()
        return redirect('subject_students', subject_pk=subject_pk)
    return render(request, 'grades/grade_confirm_delete.html', {'grade': grade})

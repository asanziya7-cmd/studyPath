from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from datetime import datetime, timedelta
from .models import StudentProfile
from .models import SubjectProgress
# Create your views here.
def intro(request):
    return render(request,'intro.html')

def register(request):
    if request.method == 'POST':
        name = request.POST.get('username')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        password = request.POST.get('password')
        student_class = request.POST.get('class_name')

        if User.objects.filter(username=email).exists():
            return render(request, 'register.html', {
                'error': 'Email already registered!'
            })

        user = User.objects.create_user(
            username=email,
            first_name=name,
            email=email,
            password=password
        )

        StudentProfile.objects.create(
            user=user,
            phone=phone,
            student_class=student_class
        )

        auth_login(request, user)

        return redirect('home')

    return render(request, 'register.html')

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('home')

    return render(request, 'login.html')
def home(request):
    return render(request,'home.html')
def forgot(request):
    return render(request,'forgot.html')
def feature(request):
    return render(request,'feature.html')
def about(request):
    return render(request,'about.html')

def timetable(request):

    if request.method == 'POST':

        subjects_text = request.POST.get('subjects', '')
        hours = request.POST.get('hours', '')
        start_time = request.POST.get('start_time', '')
        end_time = request.POST.get('end_time', '')
        days = request.POST.get('days', '5')

        subjects = [
            subject.strip()
            for subject in subjects_text.split(',')
            if subject.strip()
        ]

        try:
            hours = int(hours)
            days = int(days)

            start = datetime.strptime(start_time, '%H:%M')
            end = datetime.strptime(end_time, '%H:%M')

            available_minutes = int(
                (end - start).total_seconds() // 60
            )

            total_minutes = hours * 60
            break_minutes = 10

            if not subjects:
                raise ValueError("Please enter your subjects.")

            if hours < 1 or hours > 12:
                raise ValueError("Enter study hours between 1 and 12.")

            if days not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]:
                raise ValueError("Invalid study days.")

            if available_minutes <= 0:
                raise ValueError("End time must be after start time.")

            if total_minutes > available_minutes:
                raise ValueError( "Available time is less than your selected study hours.")
           
    

            if total_minutes + break_minutes * (len(subjects) - 1) > available_minutes:
              break_minutes = 0

            if total_minutes // len(subjects) < 15:
                raise ValueError("Add fewer subjects or more study hours.")

            study_days = [
                'Monday', 'Tuesday', 'Wednesday',
                'Thursday', 'Friday', 'Saturday', 'Sunday'
            ]

            weekly_timetable = []

            base_minutes, remainder = divmod(
                total_minutes, len(subjects)
            )

            for day_index in range(days):

                day_subjects = (
                    subjects[day_index % len(subjects):]
                    + subjects[:day_index % len(subjects)]
                )

                current_time = start

                sessions = []

                for index, subject in enumerate(day_subjects):

                    duration = base_minutes

                    if index < remainder:
                        duration += 1

                    session_end = current_time + timedelta(
                        minutes=duration
                    )

                    sessions.append({
                        'subject': subject,
                        'start': current_time.strftime('%I:%M %p'),
                        'end': session_end.strftime('%I:%M %p')
                    })

                    current_time = session_end

                    if index < len(day_subjects) - 1:
                        current_time += timedelta(
                            minutes=break_minutes
                        )

                weekly_timetable.append({
                     'day': f"Day {day_index + 1} - {study_days[day_index % 7]}",
                    'sessions': sessions
                 })
                if request.user.is_authenticated:

                   SubjectProgress.objects.filter(
                   student=request.user
                  ).exclude(subject__in=subjects).delete()

                   for subject in subjects:
                     SubjectProgress.objects.get_or_create(
                     student=request.user,
                     subject=subject
                    )

            return render(
                request,
                'timetable_result.html',
                {'weekly_timetable': weekly_timetable}
            )

        except ValueError as error:

            return render(
                request,
                'timetable.html',
                {'error': str(error)}
            )

    return render(request, 'timetable.html')
def progress(request):

    subjects = SubjectProgress.objects.filter(
        student=request.user
    )

    return render(
        request,
        'progress.html',
        {'subjects': subjects}
    )
def time(request):
    return render(request,'time.html')
def timetable_result(request):
    return render(request, 'timetable_result.html')



from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse,HttpResponseNotAllowed
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.views.decorators.csrf import csrf_exempt
from .models import Employee,MyUser
from .forms import EmployeeForm
import json
import hashlib

# User = get_user_model()

def home_page(request):
    pass

# def signup_page(request):
#     if request.method == 'POST':
#         email = request.POST.get('email')
#         pass1 = request.POST.get('password')
#         pass2 = request.POST.get('password1')

#         if pass1 != pass2:
#             return HttpResponse("Your Password and Confirm Password do not match.")
#         else:
#             my_user = User.objects.create_user(username=email, email=email, password=pass1)
#             my_user.save()
#             return redirect('login_page')
#     return render(request, 'employees/signup_page.html', {})

# def login_page(request):
#     if request.method == 'POST':
#         username = request.POST.get('email')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect('employee_list')
#         else:
#             return HttpResponse("Username (email) and password are incorrect.")
#     return render(request, 'employees/login_page.html', {})

@csrf_exempt
def signup(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            role = data.get('role')

            if not all([username, email, password, role]):
                return JsonResponse({'error': 'All fields are required!'}, status=400)

            if MyUser.objects.filter(username=username).exists():
                return JsonResponse({'error': 'Username already exists!'}, status=400)
            if MyUser.objects.filter(email=email).exists():
                return JsonResponse({'error': 'Email already registered!'}, status=400)

            user = MyUser.objects.create_user(
                username=username,
                email=email,
                password=password,
                role=role
            )
            return JsonResponse({'message': 'User registered successfully!'})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    return JsonResponse({'error': 'Invalid request method'}, status=405)


@csrf_exempt
def login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            username = data.get('username')
            password = data.get('password')

            if not username or not password:
                return JsonResponse({'error': 'Username and password are required!'}, status=400)

            # Authenticate the user using Django's built-in authentication system
            user = authenticate(username=username, password=password)

            if user is not None:
                from django.contrib.auth import login as auth_login
                auth_login(request, user)  # Log in the user
                role = getattr(user, 'role', None)  # Replace 'role' with the actual field name or logic

                # Construct the user object to send to the frontend
                user_data = {
                    'username': user.username,
                    'role': role,  # Add the user's role here
                }

                return JsonResponse({'message': 'Login successful!', 'user': user_data})
            else:
                return JsonResponse({'error': 'Invalid credentials!'}, status=400)
        except Exception as e:
            return JsonResponse({'error': f"An unexpected error occurred: {str(e)}"}, status=500)
    return JsonResponse({'error': 'Invalid request method'}, status=405)

@csrf_exempt
def logout_page(request):
    if request.method == "POST":
        logout(request)  # Clear the session and log out the user
        return JsonResponse({"message": "Logout successful"}, status=200)
    return JsonResponse({"error": "Invalid request method"}, status=400)



@csrf_exempt
def employee_list(request):
    if request.method == "GET":
        # Fetch all employees
        employees = Employee.objects.all()
        
        # Serialize the queryset
        employees_data = [
            {
                "id": emp.id,
                "name": emp.name,
                "position": emp.position,
                "email": emp.email,
                "department": emp.department,
                "joining_date": emp.joining_date.strftime("%m-%d-%y") if emp.joining_date else None,
                "salary": emp.salary,
            }
            for emp in employees
        ]
        
        return JsonResponse(employees_data, safe=False, status=200)
    
    return JsonResponse({"error": "Invalid HTTP method."}, status=405)


@csrf_exempt
def employee_create(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            email = data.get('email')
            department = data.get('department')
            position = data.get('position')
            joining_date = data.get('joining_date')
            salary = data.get('salary')

            emp = Employee.objects.create(
                name=name,
                email=email,
                department=department,
                position=position,
                joining_date=joining_date,
                salary=salary
            )

            return JsonResponse({'message': 'Employee created successfully', 'employee_id': emp.id})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return HttpResponseNotAllowed(['POST'])


@csrf_exempt
def employee_update(request, pk):
    if request.method == 'PUT':
        try:
            # Parse the request body to get the updated data
            data = json.loads(request.body)

            # Retrieve the employee to update
            emp = Employee.objects.get(pk=pk)

            # Update employee fields
            emp.name = data.get('name', emp.name)
            emp.email = data.get('email', emp.email)
            emp.department = data.get('department', emp.department)
            emp.position = data.get('position', emp.position)
            emp.joining_date = data.get('joining_date', emp.joining_date)
            emp.salary = data.get('salary', emp.salary)

            # Save the updated employee
            emp.save()

            return JsonResponse({'message': 'Employee updated successfully', 'employee_id': emp.id}, status=200)

        except Employee.DoesNotExist:
            return JsonResponse({'error': 'Employee not found'}, status=404)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid HTTP method'}, status=405)


        

@csrf_exempt
def employee_delete(request, pk):
    if request.method == 'DELETE':
        try:
            employee = get_object_or_404(Employee, pk=pk)
            employee.delete()
            return JsonResponse({"message": "Employee deleted successfully"}, status=200)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
    return JsonResponse({"error": "Invalid request method."}, status=405)

from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from .models import *
# Create your views here.

def registration(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if password != confirm_password:
            messages.error(request,'Password and Confirm password does not match')
            return redirect('registration')

        if User.objects.filter(username=username).exists():
            messages.error(request,'Username already exists')
            return redirect('registration')

        User.objects.create_user(username=username,email=email,password=password)
        messages.success(request,'Registration Successful. Please Login')
        return redirect('login')

    return render(request, 'register.html')


def user_login(request):
    if request.method == "POST":
        username_or_email = request.POST.get('username_or_email')
        password = request.POST.get('password')

        username = username_or_email

        if User.objects.filter(email=username_or_email).exists():
            user_obj = User.objects.get(email=username_or_email)
            username = user_obj.username

        user = authenticate(request,username=username,password=password)

        if user is not None:
                login(request,user)
                return redirect('dashboard')
        else:
                messages.error(request,'Invalid username/email or password')
                return redirect('login')

    return render(request,'login.html')


def dashboard(request):
    if not request.user.is_authenticated:
         return redirect('login')
    cash_list = AddCash.objects.filter(user=request.user).order_by('-datetime')
    expense_list = Expense.objects.filter(user=request.user).order_by('-datetime')

    total_cash = 0
    for cash in cash_list:
         total_cash = total_cash + cash.amount

    total_expense = 0
    for expense in expense_list:
         total_expense = total_expense + expense.amount

    balance = total_cash - total_expense

    context = {
         'cash_list':cash_list,
         'expense_list':expense_list,
         'total_cash':total_cash,
         'total_expense':total_expense,
         'balance':balance,
    }
    return render(request, "dashboard.html",context)


def add_cash(request):
     if not request.user.is_authenticated:
          return redirect('login')

     if request.method == "POST":

          source = request.POST.get('source')
          amount = request.POST.get('amount')
          description = request.POST.get('description')

          AddCash.objects.create(
               user=request.user,
               source=source,
               amount=amount,
               description=description
          )
          messages.success(request,'Cash added successfully')
          return redirect('dashboard')

     return render(request,'transaction_form.html',{'type':'cash'})


def add_expense(request):
     if not request.user.is_authenticated:
          return redirect('login')

     if request.method == "POST":

          description = request.POST.get('description')
          amount = request.POST.get('amount')

          Expense.objects.create(
               user=request.user,
               description=description,
               amount=amount
          )
          messages.success(request,'Expense added successfully')
          return redirect('dashboard')

     return render(request,'transaction_form.html',{'type':'expense'})


def profile(request):
     if not request.user.is_authenticated:
          return redirect('login')

     if request.method == "POST":
          username = request.POST.get('username')
          email = request.POST.get('email')

          if User.objects.filter(username=username).exclude(id=request.user.id).exists():
               messages.error(request,'Username already exists')
               return redirect('login')

          user = request.user
          user.username = username
          user.email = email
          user.save()

          messages.success(request,'Profile updated successfully')
          return redirect('profile')

     context = {
          'user':request.user
     }
     return render(request,'profile.html',context)


def change_password(request):
     if not request.user.is_authenticated:
          return redirect('login')

     if request.method == "POST":

          old_password = request.POST.get('old_password')
          new_password = request.POST.get('new_password')
          confirm_password = request.POST.get('confirm_password')

          if not request.user.check_password(old_password):
               messages.error(request,'Old password is wrong')
               return redirect('profile')

          if new_password != confirm_password:
               messages.error(request,'New password and confirm password does not match')
               return redirect('profile')

          user = request.user
          user.set_password(new_password)
          user.save()

          messages.success(request,'Password changed. Please login again')
          return redirect('login')
     return redirect('profile')


def user_logout(request):
     logout(request)
     return redirect('login')
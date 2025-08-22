from django.shortcuts import render,redirect
from .forms import RegistrationForm,StudentsForm,PaymentForm
from .models import*
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from django.urls import reverse
from django.urls import reverse_lazy
from django.conf import settings
import uuid
import requests
# Create your views here.


def index(request):
    department = Department.objects.all()
    materials = Materials.objects.all()
    reverse_materials = Materials.objects.all().order_by('-date_created')
    
    context = {
        'department':department,
        'material':materials,
        'reverse':reverse_materials
    }
    return render(request,'main/real_index.html',context)



def second_materials(request,pk):
    materials = Materials.objects.get(pk=pk)
    
    return render(request,'main/second_mymaterials.html',{'materials':materials})
    
    

def faculty(request):
    faculty = Faculty.objects.all()
    return render(request,'main/faculties.html',{'myfaculty':faculty})



def fac_department(request,pk):
    faculty = Faculty.objects.get(pk=pk)
    department = Department.objects.filter(myfaculty=faculty)
    context = {'faculty':faculty,'department':department}
    return render(request,'main/department.html',context)



def dep_materials(request,id):
    department=Department.objects.get(pk=id)
    materials=Materials.objects.filter(department=department)
    
    context = {
        'department':department,
        'materials':materials
    }
    return render(request,'main/dep_materials.html',context)





def contact(request):
    if request.user.is_authenticated:
        students = Students.objects.filter(myuser=request.user).first()
        first= students.first_name
        last = students.last_name
        all_names = f'{first}  {last}'  
        myemail = request.user.email
        
        try:
            if request.user.email:
                pass
        except Exception as e:
            print(e)
            print(type(e))
    else:
        return render(request, 'main/contact.html')     
            
    
    if request.method == 'POST':
        names = request.POST.get('names')
        email = request.POST.get('email')
        text = request.POST.get('text')
        students_messages = Students_Message(names=names, email=email, text=text)
        students_messages.save()
        return redirect('index')

    return render(request, 'main/contact.html',{'names':all_names,'email':myemail})
   
   


def About_us(request):
    return render(request,'main/about_us.html')


def services(request):
    return render(request,'main/services.html')




def search_bar(request):
    if request.method == 'GET':
        query = request.GET.get('query','').strip()
    
        if query:
            department = Department.objects.filter(names_of_department__icontains=query)
            print(department)
            faculty = Faculty.objects.filter(names_of_faculty__icontains=query)
            material = Materials.objects.filter(names_of_pdf_materials__icontains=query)

            results = list(department) + list(faculty) + list(material)
            print(results)
            
            return render(request,'main/search.html',{'results':results,'query':query} )  
        else:
            return redirect('index')    



def materials(request,pk):
    # Try to find Faculty first
    try:
        faculty = Faculty.objects.get(pk=pk)
        departments = Department.objects.filter(myfaculty=faculty)
        materials = Materials.objects.filter(department__in=departments)
        return render(request, 'main/materials.html', {
            'type': 'faculty',
            'title': faculty.names_of_faculty,
            'materials': materials
        })
    except Faculty.DoesNotExist:
        # If not a faculty, try as department
        department = get_object_or_404(Department, pk=pk)
        materials = Materials.objects.filter(department=department)
        return render(request, 'main/materials.html', {
            'type': 'department',
            'title': department.names_of_department,
            'materials': materials
        })

            


# def faculty_departments(request, pk):
#     faculty = get_object_or_404(Faculty, pk=pk)
#     departments = Department.objects.filter(myfaculty=faculty)

#     return render(request, 'main/faculty_departments.html', {
#         'faculty': faculty,
#         'departments': departments
#     })
            
        
def registration(request):
    if request.method == 'POST':
        username = request.POST['username']
        email =     request.POST['email']
        password1 =  request.POST['password']
        password2 =  request.POST['password2']
        
        if password1 == password2:
            if Myuser.objects.filter(username=username).exists():
                print('username already taken')
                messages.error(request, '❌ username already taken.')
                return render(request, 'authentication/registrations.html')

            else:
                if Myuser.objects.filter(email=email).exists():
                    print('email already taken')
                    messages.error(request, '❌ email already taken.')
                    return render(request, 'authentication/registration.html')
                else:
                    myregistration = Myuser.objects.create_user(username=username,email=email,password=password1)
                    myregistration.save()
                    print('registration successful')
                    messages.success(request, '✅ Login successful! Redirecting...')
                    return redirect('mylogin')
        else:
            print("password did not  match")
            messages.error(request,'⛔ password did not  match....') 
            return render(request,'authentication/registrations.html')  
    else:
        forms = RegistrationForm()
    return render(request,'authentication/registrations.html')




def mylogin(request):
    if request.user.is_authenticated:
       return redirect('index')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, '✅ Login successful! Redirecting...')
            print(f'my user is  {user}')
            return redirect('studentform')
        else:
            messages.error(request, '❌ Invalid username or password.')
            return render(request, 'authentication/login.html')

    # GET request — form not submitted yet
    return render(request, 'authentication/login.html')


    
      
    
    

def mylogout(request):
    logout(request)
    messages.success(request, '✅ Logout successful! Redirecting...')
    return redirect('mylogin')



def students(request):
    # If user is not logged in, send them to login page
    if not request.user.is_authenticated:
        return redirect('mylogin') 
    else:
        if Students.objects.filter(myuser=request.user).exists():
           return redirect('index')  
        
    if request.method == 'POST':
        form = StudentsForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.myuser = request.user  # Link to logged in user
            student.save()
            messages.success(request, '✅ Registration successful!')
            return redirect('index')
        else:
            messages.error(request, '❌ Please correct the errors below.')
    else:
        form = StudentsForm()

    return render(request, 'authentication/students.html', {'form': form})



@login_required(login_url='mylogin')
def addcart(request,id):
    mymaterial = Materials.objects.get(id=id)
    print(mymaterial)
    
    if  mymaterial:
        order,mycreated = Order.objects.get_or_create(myuser=request.user,ordered=False,defaults={'total_amount': 0.00})
        print(order)
        print(mycreated)
    
        cart,created = Cart.objects.get_or_create(myorder=order, materials=mymaterial)
        print(cart)
        print(created)
    return redirect('index')



   
def viewcart(request):
    if not request.user.is_authenticated:
        return redirect('mylogin')

    # 🔍 Get the latest order for the user (whether paid or unpaid)
    order = Order.objects.filter(myuser=request.user).order_by('-date_created').first()

    if not order:
        return render(request, 'mycart/emptycart.html')

    cart = Cart.objects.filter(myorder=order)

    if not cart.exists():
        return render(request, 'mycart/emptycart.html')

    # If the order is already paid, go to download page
    if order.ordered:
        return render(request, 'mycart/download.html', {'order': order, 'cart': cart})

    #  Else, show the cart normally
    return render(request, 'mycart/viewcart.html', {'order': order, 'cart': cart})



from django.shortcuts import get_object_or_404, redirect
from .models import Cart, Order

def remove_from_cart(request, item_id):
    item = get_object_or_404(Cart, id=item_id)

    if item.myorder.myuser != request.user:
        return redirect('myviewcart')

    # Get the order
    order = item.myorder

    # Subtract the item's price from the total before deleting
    order.total_amount -= item.price
    if order.total_amount < 0:
        order.total_amount = 0  # just in case
    order.save()

    # Delete the item
    item.delete()

    return redirect('myviewcart')




@login_required(login_url='mylogin')
def initialize_transaction(request):
    try:
        order = Order.objects.get(myuser=request.user, ordered=False)
    except Order.DoesNotExist:
        messages.error(request, "⚠️ No pending order.")
        return redirect('home')
    
    if request.method == 'POST':
        paystack_form = PaymentForm(request.POST)
        if paystack_form.is_valid():
           
            email = paystack_form.cleaned_data['email']
            phone = paystack_form.cleaned_data['phone']
            amount_naira = order.total_amount
            amount_kobo = int(amount_naira * 100)

            if amount_kobo < 100:
                messages.error(request, "⚠️ Amount must be at least ₦1.00")
                return redirect('payment_page')  

            reference = str(uuid.uuid4())

            
            Payment.objects.create(myuser=request.user,email=email,phone=phone,amount=amount_naira,reference=reference)

            headers = {
                "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
                "Content-Type": "application/json",
            }

            data = {
                "email": email,
                "amount": amount_kobo,
                "reference": reference,
                "callback_url": request.build_absolute_uri(reverse('verify_payment')),
                
                "metadata":{
                    "channel": "opay",
                    "phone":phone
                }
                
            }

            try:
                res = requests.post("https://api.paystack.co/transaction/initialize", json=data, headers=headers, timeout=10)
                response_data = res.json()
                
                # Debug print full response
                print("✅ PAYSTACK INIT RESPONSE:", response_data)

                if res.status_code == 200 and response_data.get('status'):
                    return redirect(response_data['data']['authorization_url'])  # Redirect to Paystack
                else:
                    error_message = response_data.get('message', 'Unknown error from Paystack')
                    messages.error(request, f"❌ Paystack Error: {error_message}")
            except requests.exceptions.RequestException as e:
                print("❌ REQUEST ERROR:", e)
                messages.error(request, "🚫 Network error while initializing payment. Try again.")
        else:
            messages.error(request, "❌ Invalid input. Please correct the form.")

    else:
        paystack_form = PaymentForm(initial={'amount': order.total_amount, 'email': request.user.email})

    return render(request, 'payment/paystack.html', {'paystack_form': paystack_form})





def verify_payment(request):
    reference = request.GET.get('reference')
    if not reference:
        messages.error(request, "Missing payment reference.")
        return redirect('payment_success')  # Or a failure page

    # Prepare Paystack API headers
    headers = {
    "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",  # ✅ add this
    }


    # Verify transaction
    url = f"https://api.paystack.co/transaction/verify/{reference}"
    response = requests.get(url, headers=headers)
    response_data = response.json()

    if response_data['status']:
        # Transaction verified ✅
        payment = get_object_or_404(Payment, reference=reference)

        if not payment.verified:
            payment.verified = True
            payment.save()

            # Mark user's order as paid
            try:
                order = Order.objects.get(myuser=payment.myuser, ordered=False)
                order.ordered = True
                order.save()
                messages.success(request, "✅ Payment verified successfully. Order completed.")
            except Order.DoesNotExist:
                messages.warning(request, "Payment verified, but no pending order found.")
        else:
            messages.info(request, "Payment has already been verified.")
        return redirect('payment_success')
    else:
        messages.error(request, "❌ Payment verification failed. Please try again.")
    return redirect('un_successful')
        
        
        

def flutterwave_payment(request):
    try:
        order = Order.objects.get(myuser=request.user, ordered=False)
    except Order.DoesNotExist:
        messages.error(request, "⚠️ No pending order.")
        return redirect('home')
    
    if request.method == 'POST':
        myform = PaymentForm(request.POST)
        if myform.is_valid():
            email = myform.cleaned_data['email']
            amount = order.total_amount
            tx_ref = str(uuid.uuid4())  # unique transaction ref
            
            
            Payment.objects.create(myuser=request.user,email=email,amount=amount,reference=tx_ref)

            data = {
                "tx_ref": tx_ref,
                "amount": str(amount),
                "currency": "NGN",
                "redirect_url": request.build_absolute_uri(reverse('flutterwave_callback')),
                "payment_options": "card",
                "customer": {
                    "email": email,
                },
                "customizations": {
                    "title": "PDF Purchase",
                    "description": "Purchase of premium materials",
                }
            }

            headers = {
                "Authorization": f"Bearer {settings.FLUTTERWAVE_SECRET_KEY}",
                "Content-Type": "application/json",
            }

            try:
                res = requests.post('https://api.flutterwave.com/v3/payments', json=data, headers=headers)
                result = res.json()
                print("✅ FLW Init Response:", result)

                if result['status'] == 'success':
                    return redirect(result['data']['link'])
                else:
                    messages.error(request, f"⚠️ Flutterwave error: {result.get('message', 'Unknown')}")
            except requests.exceptions.RequestException as e:
                print("❌ Flutterwave Request Error:", e)
                messages.error(request, "❌ Network error. Please try again.")
    else:
        myform = PaymentForm(initial={'amount': order.total_amount, 'email': request.user.email})

    return render(request, 'payment/flutter_wave.html', {'form': myform})
        
  
  

def flutterwave_callback(request):
    tx_ref = request.GET.get('tx_ref')
    status = request.GET.get('status')

    if not tx_ref:
        messages.error(request, "⚠️ Missing transaction reference.")
        return redirect('un_successful')

    # Verify transaction directly with Flutterwave API
    url = f"https://api.flutterwave.com/v3/transactions/verify_by_reference?tx_ref={tx_ref}"
    headers = {
        "Authorization": f"Bearer {settings.FLUTTERWAVE_SECRET_KEY}",
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",  # ✅ just like Paystack
    }

    response = requests.get(url, headers=headers)
    response_data = response.json()
    print("✅ Flutterwave Verify Response:", response_data)

    # Flutterwave responds differently from Paystack → check properly
    if response_data.get("status") == "success" and response_data.get("data", {}).get("status") == "successful":
        # Transaction verified ✅
        payment = get_object_or_404(Payment, reference=tx_ref)

        if not payment.verified:
            payment.verified = True
            payment.save()

            # Mark user's order as paid
            try:
                order = Order.objects.get(myuser=payment.myuser, ordered=False)
                order.ordered = True
                order.save()
                messages.success(request, "✅ Payment verified successfully. Order completed.")
            except Order.DoesNotExist:
                messages.warning(request, "Payment verified, but no pending order found.")
        else:
            messages.info(request, "Payment has already been verified.")
        return redirect('payment_success')

    else:
        messages.error(request, "❌ Payment verification failed. Please try again.")
        return redirect('un_successful')




def payment_success(request):
    return render(request, 'payment/success.html')


def un_success(request):
    return render(request, 'payment/un_successful.html')
  
  

     
  
     
     
     
        
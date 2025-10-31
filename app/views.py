from django.shortcuts import get_object_or_404, render
from django.shortcuts import render, redirect
from django import http,template
from .models import *
from .views import *    


def index(request):    
    querryset = RoomModel.objects.all()
    context = {'rooms': querryset}
    return render(request,"index.html",context)

def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        
        user = Customer.objects.filter(email=email, password=password).first()
        if user:
            user.isLogin = True   
            user.save()             
            request.session["user_id"] = user.id
            request.session["email"] = user.email
            return redirect("home")
        
        elif email =='admin@gmail.com' and password =='admin123':
            return redirect("adminPage")
            
        else:
            return render(request, "login.html", {"error": "Invalid email or password"})

    return render(request, "login.html")

def logout(request):
    user_id = request.session.get("user_id")
    if user_id:
        user = Customer.objects.filter(id=user_id).first()
        if user:
            user.isLogin = False
            user.save()
        request.session.flush()
    return redirect("login")

 
def about(request):    
    return render(request,"about.html")


def addRoom(request):
    if request.method == "POST":
        roomTitle = request.POST.get("roomTitle")
        location = request.POST.get("location")
        price = request.POST.get("price")
        features = request.POST.getlist("features")  
        features_str = ", ".join(features)
        description = request.POST.get("description")
        
        #garna baki
        user_id = request.session.get("user_id")
        owner = Customer.objects.get(id=user_id)
       

        room = RoomModel.objects.create(
            roomTitle=roomTitle,
            location=location,
            price=price,
            features=features_str,
            description=description,
        )

        images = request.FILES.getlist("images")
        for img in images:
            ImageModel.objects.create(room=room, image=img)

        return redirect("rooms")

    return render(request, "add-room.html")

def contact(request):    
    return render(request,"contact.html")


def rooms(request):    
    querryset = RoomModel.objects.all()
    context = {'rooms': querryset}
    return render(request,"rooms.html", context)

def signup(request):    
    if request.method == "POST":
        data = request.POST
        
        username = data.get('username')
        email = data.get('email')
        phone = data.get('phone')
        address = data.get('address')
        password = data.get('password')
        confirmPassword = data.get('confirmPassword')
        
        print(username)
        print(email)
        print(phone)
        print(address)
        print(password)
        print(confirmPassword)
        if password != confirmPassword:
            return render(request, "signup.html", {"error": "Passwords do not match!"})
        
        Customer.objects.create(
            username = username,
            email = email,
            phone = phone,
            address = address,
            password = password          
        )
        
        return render(request, 'login.html')    
        
        
    return render(request,"signup.html")

def home(request):    
    return render(request,"index.html")

def roomDetail(request,room_id):    
    room = get_object_or_404(RoomModel, id=room_id)
    return render(request,"room-detail.html", {"room": room})


def about(request):
    return render(request, "about.html")

def profile(request):
    #edit garna baki....
    
    # user_id = request.session.get("user_id")
    # if not user_id:
    #     return redirect("login")
    
    # user = get_object_or_404(Customer, id=user_id)
    
    # if request.method == "POST":
    #     user.username = request.POST.get("username")
    #     user.email = request.POST.get("email")
    #     user.phone = request.POST.get("phone")
    #     user.address = request.POST.get("address")
    #     user.save()
    #     return redirect("profile")
    
    return render(request, "profile.html")





#---------OWNER SECTION----------------->
def ownerPage(request):
    return render(request, "owner.html")

#tobe...








#----------ADMIN SECTION---------------->

def adminPage(request):
    rooms = RoomModel.objects.all()
    customer = Customer.objects.count()
    return render(request, "admin.html", {"rooms": rooms, "customers": customer})






#Admin le delete garne
def deleteRoom(request, room_id):
    room = get_object_or_404(RoomModel, id=room_id)
    room.delete()
    return redirect("adminPage")
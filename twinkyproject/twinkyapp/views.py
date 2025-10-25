from django.shortcuts import render,redirect
from django.http import JsonResponse,request
from django.urls import reverse
# code_execution_app/views.py
import mysql.connector
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.conf import settings
from.models import BankDetails
import os
from .models import userprofile,userposts
from .models import images
from . models import Postvideos
from .models import uploadeduserposts
from django.contrib.auth.decorators import login_required
from email import encoders
from email.message import Message
from email.mime.audio import MIMEAudio
from email.mime.base import MIMEBase
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import smtplib
from datetime import datetime
from django.contrib import messages
from.models import orders
import random
def main(request):
    return render(request,'main.html')
def terms(request):
    return render(request,'terms.html')

def bank_details(request):
    if request.method == 'POST':
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
            port=3306
        )
        fullname=request.POST.get('fullname','')
        email = request.POST.get('email', '')
        credit_number = request.POST.get('credit_number', '')
        phone_number = request.POST.get('phone_number', '')
        mycursor = conn.cursor()
        sql_query = "INSERT INTO bank_details(fullname,email,credit_number,phone_number) VALUES (%s,%s,%s,%s)"
        values = (fullname,email,credit_number,phone_number)
        mycursor.execute(sql_query, values)
        conn.commit()
        mycursor.execute("select * FROM bank_details")
        user_data = mycursor.fetchall()
        return redirect('bank_details')
    else:
        return render(request,'bank_details.html',{"bank_details":bank_details,"MEDIA_URL":settings.MEDIA_URL})
def vieworders(request):
    email=''
    if("email" not in request.session):
        return redirect('login')
    conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
        )
    email=request.session["email"]
    mycursor=conn.cursor()
    mycursor.execute("SELECT * FROM orderdetails where seller='"+email+"'")
    result=mycursor.fetchall()
    orderdetails=[]
    if(result!=None):
        for x in result:
                c=orders()
                c.seller=x[1]
                c.buyer=x[2]
                c.pid=x[3]
                c.date=x[4]
                orderdetails.append(c)
                print(email)
        
        return render (request,'vieworders.html',{"orderdetails":orderdetails})
    else:
     return render(request,'vieworders.html')
def buy(request,semail,pid):
    email=''
    if("email" not in request.session):
        return redirect('login')
    if request.method == 'POST':
        cardnumber=str(request.POST['card_number'])
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
            port=3306
        )
        email=request.session["email"]
        cursor=conn.cursor()
        print(email)
        cursor.execute("SELECT * FROM `bank_details`  bd inner join userdetails ud on bd.email=ud.email where ud.email='"+email+"'")
        result=cursor.fetchone()
        if(result==None):
            return render(request,'buy.html',{"status":"Bank Details does not exist"})
        else:
            creditcardno=str(result[3])
            print(creditcardno,"    :   ",cardnumber)
            if(creditcardno != cardnumber):
                return render(request,'buy.html',{"status":"Bank Details are invalid"})
            else:
                cursor.execute("insert into orderdetails(seller,buyer,pid) values('"+semail+"','"+email+"','"+pid+"')")
                conn.commit()
                return render(request,'buy.html',{"status":"Order Placed Successfully"})
    return render(request,'buy.html')
def forgotpwd(request):
 if request.method == 'POST':
    conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery"
        )
    mycursor = conn.cursor()
    email = request.POST['email']
    mycursor.execute("SELECT password FROM userdetails WHERE email='" + email + "'")
    result = mycursor.fetchone()
    if result is not None:
     pwd = str(result[0])
            # SMTP server configuration
     smtp_server = 'smtp.gmail.com'
     smtp_port = 587
     smtp_username = 'twinkymudhiraj@gmail.com'
            # For App Password, enable 2-step verification, then create an app password
    smtp_password = 'wurz fqpk raui dnvx'
            # Email content
    subject = 'Password recovery'
    body = 'This is a Password recovery email sent from ART GALLERY. ' \
                   'Your password as per registration is: ' + pwd
    sender_email = 'twinkymudhiraj@gmail.com'
    receiver_email = email
            # Create a message
    message = MIMEMultipart()
    message['From'] = sender_email
    message['To'] = receiver_email
    message['Subject'] = subject
    message.attach(MIMEText(body, 'plain'))
            # Connect to SMTP server and send the email
    with smtplib.SMTP(smtp_server, smtp_port) as server:
                server.starttls()
                server.login(smtp_username, smtp_password)
                server.sendmail(sender_email, receiver_email, message.as_string())
    message = "Password sent to the given email ID"
    return render(request, 'login.html', {'alert_message': message})
 else:
    message = "Please enter the correct email ID"
    return render(request, 'forgotpwd.html', {'alert_message': message})
def signup(request):
    return render(request,'signup.html')

def about(request):
    return render(request,'about.html')

def index(request):
    return render(request,'index.html')
def logout(request):
    try:
        if('username' in request.session):
             del request.session["username"]
    except KeyError:
        pass
    return redirect('login')
def profile(request):
    email=''
    if("email" in request.session):
        email=request.session["email"]
    conn=mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="artgallery"
            )
    mycursor=conn.cursor()
    mycursor.execute("select username,image from userdetails where email='"+email+"'")
    result=mycursor.fetchone()
    print(result)
    # get the userdet
    return render(request, 'profile.html',{"user_posts": result,"MEDIA_URL":settings.MEDIA_URL})
def videos(request):
    email=''
    if("email" in request.session):
        email=request.session["email"]
    conn=mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="artgallery"
            )
    mycursor=conn.cursor()
    mycursor.execute("select artname,artistname,description,materials,up.video,ud.username ,ud.image as userimage from userposts up inner JOIN userdetails ud on up.email=ud.email;")
    result=mycursor.fetchall()
    userposts=[]
    if(result!=None):
            for x in result:
                s=Postvideos()
                s.artname=x[0]
                s.artistname=x[1]
                s.description=x[2]
                s.video=x[4]
                s.materials=x[3]
                s.username=x[5]
                s.userimage=x[6]
                userposts.append(s)
                print(userposts)
    return render(request,'videos.html',{"userposts":userposts,"MEDIA_URL":settings.MEDIA_URL})
def paintings(request):
    email=''
    if("email" in request.session):
        email=request.session["email"]
    conn=mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="artgallery"
            )
    mycursor=conn.cursor()
    mycursor.execute("select artname,artistname,price,description,materials,up.image,ud.username ,ud.image as userimage,ud.email,pid from userposts up inner JOIN userdetails ud on up.email=ud.email;")
    result=mycursor.fetchall()
    userposts=[]
    if(result!=None):
     for x in result:
        s=images()
        s.artname=x[0]
        s.artistname=x[1]
        s.price=x[2]
        s.description=x[3]
        s.materials=x[4] 
        s.image=x[5]
        s.username=x[6]
        s.userimage=x[7]
        s.email=x[8]
        s.pid=x[9]
        userposts.append(s)
    return render (request,'paintings.html',{"userposts":userposts,"MEDIA_URL":settings.MEDIA_URL} )
def posts(request):
    conn=mysql.connector.connect(
                host="localhost",
                user="root",
                password="",
                database="artgallery"
            )
    email=''
    if( "email" in request.session):
        email=request.session["email"]
    mycursor=conn.cursor()
    mycursor.execute("select * from userposts where email='"+email+"'")
    result=mycursor.fetchall()
    userposts=[]
    if(result!=None):
        for x in result:
            s=uploadeduserposts()
            s.image=x[9]
            s.video=x[10]
            s.artname=x[2]
            s.artistname=x[3]
            s.price=x[7]
            s.description=x[8]
            s.materials=x[5]
            userposts.append(s)
            conn.close()
    print(userposts)
    return render(request,'posts.html',{"userprofile": userprofile,"userposts":userposts,"MEDIA_URL":settings.MEDIA_URL})
def signup(request):
    if request.method == 'POST':
        # Get form data
       
        # Connect to the database
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
            port=3306
        )
        uploaded_image = request.FILES['image_input']
        saved_image_path = handle_uploaded_file(uploaded_image)
        username = request.POST['username']
        email = request.POST['useremail']
        password = request.POST['userpassword']
        print(saved_image_path)
        image = saved_image_path.split("\\")[1]
        # Create a cursor
        mycursor = conn.cursor()

        # Execute the SQL INSERT query using the cursor
        query = "INSERT INTO userdetails (username, email, password,image) VALUES (%s, %s, %s,%s)"
        values = (username, email, password, image)
        mycursor.execute(query, values)
        conn.commit()

        # mycursor.execute("SELECT username, image FROM userdetails WHERE email = %s", (email,))
        # user_data = mycursor.fetchone()
        # Close the cursor and the database connection
        
        
            # Pass the user's name and image path to the profile.html template
        return redirect('login')
    
    else:
        return render(request, 'signup.html')
def login(request):
    if request.method == 'POST':
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
        )
        email=request.POST['useremail']
        password=request.POST['userpassword']
        mycursor = conn.cursor()
        mycursor.execute("select * from userdetails where email='"+email+"' and password='"+password+"'")
        result=mycursor.fetchone()
        if(result!=None):
            print(email)
            request.session["email"]=email
            return redirect('paintings')
        else:
            return render(request,"paintings.html",{"status":"invalid credentials"})
    else:
        return render(request,'login.html')
    
    
    # Get the URL of the code execution view
    #code_execution_url = reverse('code_execution')


def handle_uploaded_file(uploaded_file):
    # Define the directory where you want to save the uploaded files
    upload_dir = 'media'
    
    # Create the upload directory if it doesn't exist
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
    
    # Generate a unique file name (you can modify this as needed)
    file_name = os.path.join(upload_dir, uploaded_file.name)
    
    # Open the destination file and save the uploaded file data into it
    with open(file_name, 'wb+') as destination:
        for chunk in uploaded_file.chunks():
            destination.write(chunk)
    
    # Return the path to the saved file
    return file_name
def post(request):
    if request.method == 'POST':
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="artgallery",
            port=3306
        )
        uploaded_image = request.FILES.get('image_input')
        saved_image_path = handle_uploaded_file(uploaded_image)
        uploaded_video = request.FILES.get('video_input')
        saved_video_path = handle_uploaded_file(uploaded_video)
        email = request.POST.get('email_input', '')
        artname = request.POST.get('artname_input', '')
        artistname = request.POST.get('artistname_input', '')
        materials = request.POST.get('materials_input', '')
        mobilenumber = request.POST.get('mobileno_input', '')
        upi_id = request.POST.get('upi_id_input', '')
        price = request.POST.get('price_input', '')
        description = request.POST.get('description_input', '')
        print(saved_image_path,saved_video_path)
        image = saved_image_path
        video = saved_video_path

        image = saved_image_path.split("\\")[1]
        video = saved_video_path.split("\\")[1]
        print('image  :      ',image)
        print('image  :      ',image)
        mycursor = conn.cursor()
        sql_query = "INSERT INTO userposts(email,artname,artistname,materials,mobileno,upi_id,price,description,image,video) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        values = (email,artname, artistname, materials, mobilenumber, upi_id, price, description, image, video)
        mycursor.execute(sql_query, values)
        conn.commit()
        if request.session.get('email'):
         email = request.session['email']
         mycursor.execute("select * FROM userposts WHERE email = %s", (email,))
        user_data = mycursor.fetchall()
        # Close the cursor and the database connection
        print(image)
        print(video)
            # Pass the user's name and image path to the profile.html template
        return redirect('profile')
    
    else:
        return render(request,'post.html',{"userposts":userposts,"MEDIA_URL":settings.MEDIA_URL})



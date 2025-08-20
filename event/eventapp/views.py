from django.shortcuts import get_object_or_404


from rest_framework.response import Response
from django.core.mail import send_mail
from rest_framework.views import APIView
from django.contrib.auth.hashers import make_password,check_password
from .serializers import registerserializers,blood_donorserializers
from rest_framework import status
from.models import register,Blood_donor

class Register(APIView):
    
    def post(self,request):
        data=request.data.copy()
       
        name=request.data.get('name')
        email=request.data.get('email')
        password=request.data.get('password')
        
        data['password']=make_password(password)

        if not name or not password or not email:
            return Response({"message":"All fields must be filled "},status=status.HTTP_400_BAD_REQUEST)
        

        
        
        if register.objects.filter(email=request.data.get('email')).exists():
            return Response({"this email already taken sir"},status=status.HTTP_400_BAD_REQUEST)
        
        s=registerserializers(data=data)
        
        if s.is_valid():
            user = s.save()
          

            return Response({"message":"registered successfully","user_id":user.id,"user.email":user.email},status=status.HTTP_201_CREATED)
        else:
            return Response(s.errors,status=status.HTTP_400_BAD_REQUEST)

class Login(APIView):
    
    def post(self,request):

        
        email=request.data.get('email')
        password=request.data.get('password')
        user= register.objects.filter(email=email).first()
        if user and check_password(password,user.password):
           
            return Response({"message":"login successfull sir",
                             "user_id":user.id},status=status.HTTP_200_OK)
        else:
            return Response({"invalid data"},status=status.HTTP_400_BAD_REQUEST)



class reset(APIView):
    
    
    def put(self,request,s):
        donor=get_object_or_404(register,pk=s)
        new_name=request.data.get('name')

        new_password=request.data.get('new_password')
        confirm_password=request.data.get('confirm_password')
       

      

        if new_password!=confirm_password:
            return Response({"message":"Both password must be same"},status=status.HTTP_400_BAD_REQUEST)

        
        fields=[]
        if new_name:
            donor.name=new_name
            fields.append('name')
        if new_password:
            donor.password=make_password(new_password)
        
            fields.append('password')
        if fields:
            donor.save(update_fields=fields)
            return Response({"message":"your details are updated"},status=status.HTTP_200_OK)
        return Response({"message": "No changes made"}, status=status.HTTP_400_BAD_REQUEST)

        

class blood_donor(APIView):
    def post(self,request):
        
        data=request.data.copy()
        blood_group=request.data.get('blood_group').upper()
        email=request.data.get('email')
        location=request.data.get('location')
        phone_number=request.data.get('phone_number')

        donor=register.objects.filter(email=email).first()

        if not donor:
            return Response({"please enter the same email when you registered"},status=status.HTTP_400_BAD_REQUEST)
        
        data['user']=donor.id

        s=blood_donorserializers(data=data)
        group=['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

        if blood_group not in group:
            return Response({"message":"you entered the invalid blood_group "},status=status.HTTP_400_BAD_REQUEST)
        
        if s.is_valid():
            s.save()
            return Response({"message":"you registered as donor whenever need of your blood group we sent you email and sms thank you"},status=status.HTTP_200_OK)
        
        return Response(s.errors,status=status.HTTP_400_BAD_REQUEST)



class Request_blood(APIView):
    def post(self,request):
        
        patient_name=request.data.get('patient_name')
        blood_group_need=request.data.get('blood_group_need').upper()
        location=request.data.get('location').lower()
        area=location.split(",")[-1].strip()
        message=request.data.get('message')

        if not patient_name or not blood_group_need or not location or not  message:
            return Response({"message":"all fields must be required with original details"},status=status.HTTP_400_BAD_REQUEST)
        
        donor=Blood_donor.objects.filter(blood_group=blood_group_need,location__icontains=area)

        if not donor:
            return Response({"message:no matching persons available"},status=status.HTTP_400_BAD_REQUEST)
        
        msg=f"BLOOD URGENT FOR THIS PERSON\n PATIENT NAME :    {patient_name}\n BLOOD GROUP NEED :   {blood_group_need}\n LOCATION :  {location}\n MESSAGE :   {message}\n If your are available please help thwm sir"

        for donors in donor:
            send_mail(
                subject='urgent blood need',
                message=msg,
                from_email='sathyagandhi111@gmail.com',
                recipient_list=[donors.email],
                fail_silently=False

            )
        return Response({"message":"EMAIL sent to the matching donors"},status=status.HTTP_200_OK)

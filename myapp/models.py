from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import ValidationError
import fitz  
import docx
import os

# Create your models here.

class Myuser(AbstractUser):
    email = models.EmailField(unique=True)
    USERNAME_FIELD='username'
    REQUIRED_FIELDS=['email']
    
   
    
    def save(self,*args,**kwargs):
        cc =self.username.capitalize()
        print(cc)
        super().save(*args,**kwargs)
    def __str__(self):
        return f'{self.username}'
    
    class Meta:
        verbose_name_plural = '1 Users'
        # ordering = ['username']
        
    
    
Gender = [
    ('Male','Male'),
    ('Female','Female')
]

def only_number(value):
    try:
        if value.isdigit()==False:
            raise ValidationError('can only contain numbers')
        else:
            pass
        
    except Exception as e:
        print(type(e))
        print(f'Error: {e}')    
    
    
    
class Students(models.Model):
    myuser = models.OneToOneField(Myuser, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=200)
    last_name = models.CharField(max_length=200)
    phone_number = models.CharField(max_length=50,validators=[only_number]) 
    gender = models.CharField(max_length=100, choices=Gender)
    department = models.CharField(max_length=200) 
    faculty = models.CharField(max_length=200)  
    institution = models.CharField(max_length=50)
    student_status = models.BooleanField(default=False,editable=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def save(self,*args,**kwargs):
        first_name= self.first_name.capitalize()
        self.first_name=first_name
        last_name= self.last_name.capitalize()
        self.last_name=last_name
        department= self.department.capitalize()
        self.department=department
        faculty= self.faculty.capitalize()
        self.faculty=faculty
        myinsitution = self.institution.capitalize()
        self.institution=myinsitution
        
        try:
            if self.first_name != None:
                c =self.student_status  = True
                print(c)
            else:
                a =self.student_status = False
                print(a)
                
        except  Exception as e:
            print(type(e))
            print(f'Error: {e}')   
            
        super().save(*args,**kwargs)     
                  
    def __str__(self):
        return f'first_name: {self.first_name}| last_name: {self.last_name}| phone: {self.phone_number}| status: {self.student_status}'
    
    class Meta:
        verbose_name_plural = '2 Students'   
        ordering =['-date_created']        
        
        
        
   
class Faculty(models.Model):
    names_of_faculty =models.CharField(max_length=500)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.names_of_faculty
    
    class Meta:
        verbose_name_plural = '3 Faculty'
        ordering = ['names_of_faculty']
        


class Department(models.Model):
    myfaculty = models.ForeignKey('Faculty', on_delete=models.CASCADE)
    names_of_department = models.CharField(max_length=500)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.names_of_department
    
    class Meta:
        verbose_name_plural = '4 Department'
        ordering = ['names_of_department']
        
        
        


class Materials(models.Model):
    department = models.ForeignKey('Department', on_delete=models.CASCADE)
    names_of_pdf_materials = models.CharField(max_length=500)
    number_of_pages = models.IntegerField()
    number_of_chapters = models.CharField(max_length=100)
    format_of_materials = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=5000.00)
    pdf_document = models.FileField(upload_to='pdf/') 
    
    
    abstract_pdf = models.FileField(upload_to='pdf/',null=True, blank=True)
    abstract = models.TextField(blank=True, null=True)

    introduction_pdf = models.FileField(upload_to='pdf/',null=True, blank=True)  
    introduction = models.TextField(blank=True, null=True)

    chapter1_pdf = models.FileField(upload_to='pdf/',null=True, blank=True)
    chapter1 = models.TextField(blank=True, null=True)

    conclusion_pdf = models.FileField(upload_to='pdf/',null=True, blank=True)
    conclusion = models.TextField(blank=True, null=True)
    
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    
    def extract_text_from_pdf(self, path):
        try:
            doc = fitz.open(path)
            text = "".join(page.get_text() for page in doc)
            doc.close()
            return text.strip()
        except Exception as e:
            print(f"Error reading PDF: {e}")
            return ""

    def extract_text_from_docx(self, path):
        try:
            doc = docx.Document(path)
            return "\n".join([para.text for para in doc.paragraphs]).strip()
        except Exception as e:
            print(f"Error reading DOCX: {e}")
            return ""

    def read_file_content(self, filefield):
        if not filefield:
            return ""
        path = filefield.path
        ext = os.path.splitext(path)[1].lower()

        if ext == ".pdf":
            return self.extract_text_from_pdf(path)
        elif ext == ".docx":
            return self.extract_text_from_docx(path)
        else:
            return ""

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        updated_fields = []

        abstract_text = self.read_file_content(self.abstract_pdf)
        if abstract_text:
            self.abstract = abstract_text
            updated_fields.append('abstract')

        intro_text = self.read_file_content(self.introduction_pdf)
        if intro_text:
            self.introduction = intro_text
            updated_fields.append('introduction')

        chapter1_text = self.read_file_content(self.chapter1_pdf)
        if chapter1_text:
            self.chapter1 = chapter1_text
            updated_fields.append('chapter1')

        conclusion_text = self.read_file_content(self.conclusion_pdf)
        if conclusion_text:
            self.conclusion = conclusion_text
            updated_fields.append('conclusion')

        if updated_fields:
            super().save(update_fields=updated_fields)    
            
            
    def __str__(self):
            return self.names_of_pdf_materials    
        
     
    class Meta:
        verbose_name_plural = '5 Materials'
        ordering = ['names_of_pdf_materials']


    
class Order(models.Model):
    myuser = models.ForeignKey(Myuser,on_delete=models.CASCADE)
    ordered = models.BooleanField(default=False)
    total_amount = models.DecimalField(max_digits=10,decimal_places=2) 
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.myuser}'
    
    class Meta:
        verbose_name_plural = '7 Order'
        ordering = ['-date_created']
        
        
     
class Cart(models.Model):
    myorder = models.ForeignKey(Order,on_delete=models.CASCADE)
    materials = models.ForeignKey(Materials,on_delete=models.CASCADE) 
    price = models.DecimalField(max_digits=10,decimal_places=2) 
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    def save(self,*args,**kwargs):
        myprice = self.materials.price 
        self.price = myprice
        print(self.price)
        super().save(*args,**kwargs)
        
        
        myorder = self.myorder
        y = myorder.cart_set.all()
        total = sum(x.price for x in y)
        myorder.total_amount=total
        myorder.save()
        
    def __str__(self):
        return f'{self.myorder.myuser}'   
    
     
    class Meta:
        verbose_name_plural = '6 Cart'
        ordering = ['-date_created']    
        
  


class Payment(models.Model):
    myuser = models.ForeignKey(Myuser, on_delete=models.CASCADE)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    reference = models.CharField(max_length=200, unique=True)
    verified = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.email
    
    class Meta:
        verbose_name_plural = '8 Payment'
        ordering = ['-date_created']
     
     
     
class List_of_all_payment(models.Model):
    myuser = models.CharField(max_length=100)
    amount = models.CharField(max_length=100)
    verify_payment = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.myuser
    
    class Meta:
        verbose_name_plural = '9 List of all payment'
        ordering = ['-date_updated']


 
class Message(models.Model):
    topic = models.CharField(max_length=500)
    news = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    
        
    def __str__(self):
        return self.topic
    
    class Meta:
        verbose_name_plural = '98 Messages'
        ordering = ['-date_updated']



class Students_Message(models.Model):
    names=models.CharField(max_length=500)
    email=models.EmailField()
    text=models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return f"{self.id}"
    
    class Meta:
        verbose_name_plural = '99 Students_Message'
        ordering = ['-date_created']
    
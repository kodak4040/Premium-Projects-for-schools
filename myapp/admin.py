from django.contrib import admin
from myapp.models import *
from django.utils.html import format_html


class MyuserAdmin(admin.ModelAdmin):
    list_display = ['id','username','email','is_active','is_staff','is_superuser']
    search_fields = ['username','email']
    
    fieldsets = (
        ('user_data',{'fields':['username','email','is_active']}),
        ('position',{'fields':['is_staff']}),
        ('ownner',{'fields':['is_superuser']})
    )
admin.site.register(Myuser,MyuserAdmin)
  
    
  
class StudentsAdmin(admin.ModelAdmin):
    list_display = ['id','myuser','first_name','last_name','phone_number','gender','department','faculty','institution','student_status','date_created']
    search_fields = ['id','first_name','last_name','department']
    readonly_fields = ['id','first_name','last_name','phone_number','gender','department','faculty','institution','student_status','date_created']
    fieldsets =(
        ('student_data',{'fields':['myuser','first_name','last_name','phone_number','gender']}),
    )
    
admin.site.register(Students,StudentsAdmin)  


def custom_first_name(self, obj):
        return format_html('<span style="white-space:nowrap">First name</span>')

custom_first_name.short_description = 'First name'


class FacultyAdmin(admin.ModelAdmin):
    list_display = ['id','names_of_faculty','date_created','date_updated']  
    readonly_fields = ['id','date_created','date_updated'] 
    search_fields = ['id','names_of_faculty']
    list_display_links = ['names_of_faculty']
    
    fieldsets = (
        ('all faculty',{'fields':['id','names_of_faculty','date_created','date_updated']}),
    )
admin.site.register(Faculty,FacultyAdmin) 



class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['id','myfaculty','names_of_department','date_created','date_updated']
    readonly_fields = ['id','date_created','date_updated']
    search_fields = ['id','names_of_department','date_created']
    list_display_links = ['id','names_of_department']
    
    fieldsets =  (
        ('Department details',{'fields':['id','myfaculty','names_of_department']}),
        ('Date detail',{'fields':['date_created','date_updated']}),
    )
admin.site.register(Department,DepartmentAdmin)


class MaterialsAdmin(admin.ModelAdmin):
    list_display = ['id','names_of_pdf_materials','number_of_pages','number_of_chapters','format_of_materials','price','pdf_document']
    search_fields = ['names_of_pdf_materials','number_of_pages','number_of_chapters','format_of_materials','price','pdf_document']
    list_display_links = ['id','names_of_pdf_materials','number_of_pages','number_of_chapters']
admin.site.register(Materials,MaterialsAdmin)   



class OrderAdmin(admin.ModelAdmin):
    list_display = ['id','myuser','ordered','total_amount','date_created','date_updated']
    search_fields = ['id','ordered','total_amount','date_created','date_updated']
    readonly_fields = ['id','date_created','date_updated']
    
    fieldsets = (
        ('All order',{'fields':['id','myuser','ordered','total_amount','date_created','date_updated']}),
    )
admin.site.register(Order,OrderAdmin)



class CartAdim(admin.ModelAdmin):
    list_display = ['id','myorder','materials','price','date_created','date_updated']
    search_fields = ['id','price','date_created','date_updated']
    readonly_fields = ['id','date_created','date_updated']
    
    fieldsets = (
        ('All cart',{'fields':['id','myorder','materials','price','date_created','date_updated']}),
    )
admin.site.register(Cart,CartAdim)


  
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['id','myuser','email','phone','amount','reference','verified','date_created']
    readonly_fields = ['id','myuser','email','phone','amount','reference','verified','date_created']
    search_fields = ['id','email','amount','verified']
    
    fieldsets =(
        ('all payment',{'fields':['id','myuser','email','phone','amount','reference','verified','date_created']}),
    )
admin.site.register(Payment,PaymentAdmin)   

 

class List_of_all_paymentAdmin(admin.ModelAdmin):
    list_display = ['id','amount','verify_payment','date_created','date_updated']
    search_fields = ['id','amount','verify_payment','date_created','date_updated']
    readonly_fields = ['id','amount','verify_payment','date_created','date_updated']
    
    fieldsets = (
        ('All payment',{'fields':['id','amount','verify_payment','date_created','date_updated']}),
    )
admin.site.register(List_of_all_payment,List_of_all_paymentAdmin)



class MessagesAdmin(admin.ModelAdmin):
    list_display = ['topic','news','date_created','date_updated']
    
admin.site.register(Message,MessagesAdmin,)    
    



class Students_MessageAdmin(admin.ModelAdmin):
    list_display = ['id','names','email','text']
    readonly_fields = ['id','names','email','text']
    fieldsets = (
        ('Students info details',{'fields':['id','names','email']}),
        ('Students info text',{'fields':['text']})
    )

admin.site.register(Students_Message,Students_MessageAdmin)    
  
        
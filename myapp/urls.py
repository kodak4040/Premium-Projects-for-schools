from django.urls import path
from myapp import views
from django.urls import re_path

urlpatterns =[
    #authentications
    path('', views.index,name='index'),
    path('registration/', views.registration,name='myregistration'),
    path('login/',views.mylogin,name='mylogin'),
    path('logout/',views.mylogout,name='mylogout'),
    path('student/',views.students,name='studentform'),
    
    
    #main
    path('faculty/',views.faculty,name='faculty'),
    path('fac_material/<int:pk>/',views.fac_department,name='myfac_material'),
    path('dep_materials/<int:id>/',views.dep_materials,name='dep_materials'),
    re_path(r'^contact(?:/(?P<pk>\d+))?/$', views.contact, name='contact'),
    path('About_us/',views.About_us,name='About_us'),
    path('services/',views.services,name='services'),
    path('search_bar/',views.search_bar, name='search_bar'),
    path('materials/<int:pk>/',views.materials,name='my_materials'),
    path('second_materials/<int:pk>/',views.second_materials,name='second_materials'),
    # path('faculty/<int:pk>/', views.faculty_departments, name='faculty_departments'),


    #cart
    path('addcart/<int:id>/',views.addcart,name='addcart'),
    path('viewcart/',views.viewcart,name='myviewcart'),
    path('remove-from-cart/<int:item_id>/', views.remove_from_cart, name='remove_from_cart'),


    #gatement payway
    path('initiate-payment/', views.initialize_transaction, name='initiate_payment'),
    path('verify/', views.verify_payment, name='verify_payment'),
    path('payment-success/', views.payment_success, name='payment_success'),
    path('un_successful/', views.un_success, name='un_successful'),
    path('pay/flutterwave/', views.flutterwave_payment, name='flutterwave_payment'),
    path('flutterwave/callback/', views.flutterwave_callback, name='flutterwave_callback'),
    
]

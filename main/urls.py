from django.urls import path
from .views import *

urlpatterns = [
    path('',home,name='home'),
    path('filter/<int:id>/',filter_by_category,name='filter'),
    path('detail/food/<int:id>/',detail_food,name='detail'),
    path('add/<int:food_id>',add_foodmark,name='foodmark'),
    path('add/comment/<int:food_id>/',add_comment,name='add_comment'),
    path('update/comment/<int:comment_id>/',update_comment,name='update_comment'),
    path('delete/comment/<int:comment_id>/',delete_comment,name='delete_comment'),
    path('liked/foods/',liked_foods,name='liked_foods'),
    path('add/reservation/',add_reservation,name='add_reservation'),
]
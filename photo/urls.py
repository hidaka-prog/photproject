from django.urls import path
from . import views

app_name = 'photo'

urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('post/', views.CreatePhotoView.as_view(), name='post'),
    path('post_done/', views.PostSuccessView.as_view(), name='post_done'),

    # カテゴリ別一覧
    path('photos/<int:category>/',  # ←スラッシュを追加！
         views.CategoryView.as_view(),
         name='photos_cat'),

    # ユーザー別一覧
    path('user-list/<int:user_id>/',  # ←user_id に変更済み
         views.UserView.as_view(),
         name='user_list'),


    path('photo-detail/<int:pk>',
         views.DetailView.as_view(),
         name='photo_detail'),

    path('mypage/', views.MypageView.as_view(), name='mypage'),

    path('photo/<int:pk>/delete/',
         views.PhotoDeleteView.as_view(),
         name='photo_delete'
        ),


     path('contact/',
          views.ContactView.as_view(),
          name='contact'
          ),

]



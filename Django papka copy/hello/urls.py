from django.urls import path
from .views import HomeView, AboutView, form_view, register_view, validation_view, chat_register, chat
from hello import views

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('form/', form_view, name='form'),
    path('register/', register_view, name='register'),
    path('validate/', validation_view, name='validate'),
    path('chat-register/', chat_register, name='chat_register'),
    path('chat/', chat, name='chat'),
    path('register/', views.register, name='register'),
    
    # Маршруты для блога (теперь они внутри списка!)
    path('blog/', views.blog_list, name='blog_list'),
    path('blog/<int:article_id>/', views.article_detail, name='article_detail'),
    path('blog/create/', views.article_create, name='article_create'),
    path('blog/<int:article_id>/edit/', views.article_edit, name='article_edit'),
    path('blog/<int:article_id>/delete/', views.article_delete, name='article_delete'),
]


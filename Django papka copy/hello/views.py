from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import datetime
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.core.paginator import Paginator

from .models import ChatUser, Message, Article
from .forms import CommentForm, UserForm, UserRegistrationForm, ValidationForm, ChatUserForm, MessageForm, MessageEditForm, ArticleForm

class HomeView(TemplateView):
    template_name = 'hello/index.html'
    extra_context = {'title': 'Главная страница', 'description': 'Добро пожаловать!'}

class AboutView(TemplateView):
    template_name = 'hello/about.html'
    extra_context = {'title': 'О нас', 'description': 'Информация о проекте.'}

def form_view(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            return render(request, 'hello/form_page.html', {'form': form, 'data': form.cleaned_data})
    else:
        form = UserForm()
    return render(request, 'hello/form_page.html', {'form': form})

def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            print(form.cleaned_data)
    else:
        form = UserRegistrationForm()
    return render(request, 'hello/registration.html', {'form': form})

def validation_view(request):
    if request.method == 'POST':
        form = ValidationForm(request.POST)
        if form.is_valid():
            pass
    else:
        form = ValidationForm()
    return render(request, 'hello/validation.html', {'form': form})

def chat_register(request):
    if request.method == 'POST':
        form = ChatUserForm(request.POST)
        if form.is_valid():
            user = form.save()
            request.session['user_id'] = user.id
            return redirect('chat')
    else:
        form = ChatUserForm()
    return render(request, 'hello/chat_register.html', {'form': form})

def chat(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('chat_register')
    
    user = ChatUser.objects.get(id=user_id)
    
    # Обработка POST запросов
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'send':
            form = MessageForm(request.POST)
            if form.is_valid():
                message = form.save(commit=False)
                message.user = user
                message.save()
                
        elif action == 'edit':
            msg_id = request.POST.get('message_id')
            try:
                msg = Message.objects.get(id=msg_id, user=user)
                form = MessageEditForm(request.POST, instance=msg)
                if form.is_valid():
                    form.save()
                    messages.success(request, 'Сообщение успешно отредактировано.')
            except Message.DoesNotExist:
                messages.error(request, 'Ошибка доступа.')
                
        elif action == 'delete':
            msg_id = request.POST.get('message_id')
            try:
                msg = Message.objects.get(id=msg_id, user=user)
                msg.is_deleted = True
                msg.save()
                messages.warning(request, 'Сообщение удалено и перемещено в архив.')
            except Message.DoesNotExist:
                messages.error(request, 'Ошибка доступа.')

        elif action == 'restore':
            msg_id = request.POST.get('message_id')
            try:
                msg = Message.objects.get(id=msg_id, user=user)
                msg.is_deleted = False
                msg.save()
                messages.success(request, 'Сообщение восстановлено.')
            except Message.DoesNotExist:
                pass
                
        return redirect('chat')

    # Обработка GET запросов и фильтрация
    form = MessageForm()
    date_filter = request.GET.get('date_filter')
    
    chat_messages = Message.objects.all().order_by('created_at')
    
    if date_filter:
        try:
            filter_date = datetime.strptime(date_filter, '%Y-%m-%d').date()
            chat_messages = chat_messages.filter(created_at__date=filter_date)
        except ValueError:
            pass

    return render(request, 'hello/chat.html', {
        'form': form, 
        'chat_messages': chat_messages,
        'current_user': user,
        'date_filter': date_filter
    })


# --- ЛОГИКА БЛОГА ---

def blog_list(request):
    articles_list = Article.objects.all().order_by('-created_at')
    paginator = Paginator(articles_list, 3)  # По 3 статьи на страницу

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'hello/blog_list.html', {'page_obj': page_obj})


@login_required # Только для авторизованных!
def article_create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            # Сохраняем статью, но пока не отправляем в базу
            article = form.save(commit=False)
            # Автором назначаем того, кто сейчас авторизован на сайте
            article.author = request.user 
            article.save() # Теперь сохраняем окончательно
            return redirect('blog_list')
    else:
        form = ArticleForm()
        
    return render(request, 'hello/article_create.html', {'form': form})


@login_required
def article_edit(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    # Проверка прав: редактировать может только автор!
    if article.author != request.user:
        return redirect('blog_list')
        
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES, instance=article)
        if form.is_valid():
            form.save()
            return redirect('article_detail', article_id=article.id)
    else:
        form = ArticleForm(instance=article)
        
    return render(request, 'hello/article_create.html', {'form': form, 'is_edit': True})


@login_required
def article_delete(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    # Удалить тоже может только автор
    if article.author == request.user:
        article.delete()
    return redirect('blog_list')


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Автоматически входим после регистрации
            return redirect('blog_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


def article_detail(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    comments = article.comments.all()  # Получаем все комментарии к статье
    
    if request.method == 'POST':
        # Комментировать могут только вошедшие пользователи
        if not request.user.is_authenticated:
            return redirect('login')
            
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.article = article
            comment.author = request.user
            comment.save()
            return redirect('article_detail', article_id=article.id)
    else:
        form = CommentForm()

    return render(request, 'hello/article_detail.html', {
        'article': article,
        'comments': comments,
        'form': form,
    })
from django import forms
from .models import ChatUser, Message, Article
from .models import Article, Comment

class UserForm(forms.Form):
    name = forms.CharField(label='Имя', max_length=100)
    age = forms.IntegerField(label='Возраст', min_value=1, max_value=120)
    
    LANGUAGES = [
        ('Python', 'Python'),
        ('JavaScript', 'JavaScript'),
        ('C++', 'C++'),
        ('Roblox Luau', 'Roblox Luau'),
    ]
    languages = forms.MultipleChoiceField(
        label='Языки программирования',
        choices=LANGUAGES,
        widget=forms.CheckboxSelectMultiple
    )

class UserRegistrationForm(forms.Form):
    name = forms.CharField(
        label='Ваше имя',
        help_text='Введите ваше полное имя.',
        initial='Иван Иванов', 
        max_length=100
    )
    email = forms.EmailField(
        label='Ваш Email',
        help_text='Введите ваш действующий адрес электронной почты.',
        initial='example@email.com'
    )
    birth_date = forms.DateField(
        label='Дата рождения',
        help_text='Выберите дату вашего рождения.',
        widget=forms.SelectDateWidget(years=range(1950, 2025))
    )
    resume = forms.FileField(
        label='Резюме',
        help_text='Загрузите файл с вашим резюме (PDF, DOCX и т.д.).'
    )

class ValidationForm(forms.Form):
    name = forms.CharField(label='Имя', required=True)
    email = forms.EmailField(label='Email', required=False)
    password = forms.CharField(label='Пароль', widget=forms.PasswordInput, min_length=8)

class ChatUserForm(forms.ModelForm):
    class Meta:
        model = ChatUser
        fields = ['name']

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']

class MessageEditForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['text']

class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'image'] # Добавили 'image'
        # ... остальной код виджетов остается без изменений
        # Немного красоты для полей ввода (HTML-классы)
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите заголовок...'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 6, 'placeholder': 'Напишите текст статьи...'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Напишите ваш комментарий...'}),
        }
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import TextEntry, Input_sen

class LoginForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'password']

class TextEntryForm(forms.ModelForm):
    class Meta:
        model = TextEntry
        fields = ['text']

class SenForm(forms.ModelForm):
    class Meta:
        model = Input_sen
        fields = ['sen']

class Data:
    
    sen[0] = '總成績50-59分者需要參加補考\
    ，補考為CLOSE BOOK EXAM，補考總共五題，1題從第一次期中考、1題從第二次期中考、\
        3題從期末考，補考同學請在下禮拜一（1/8）下午2點至41X08實驗室進行補考，若有其他問題請聯絡助教。'
    sen1 = ''
    sen2 = ''
    sen3 = ''
    sen4 = ''
    sen5 = ''
    # sen[5]
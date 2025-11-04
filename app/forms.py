from django import forms
from app.models import *

class TopicDjForm(forms.Form):
    topic_name=forms.CharField()


class WebpageDjForm(forms.Form):
    topic_name=forms.ModelChoiceField(queryset=Topic.objects.all())
    name=forms.CharField()
    url=forms.URLField()
    email=forms.EmailField()



class AccessrecordDjForm(forms.Form):
    name=forms.ModelChoiceField(queryset=Webpage.objects.all())
    author=forms.CharField()
    date=forms.DateField()
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':20,'rows':2}))



class TopicModelForm(forms.ModelForm):
    class Meta:
        model=Topic
        fields='__all__'

    

class WebpageModelForm(forms.ModelForm):
    remail=forms.EmailField()
    bot=forms.CharField(widget=forms.HiddenInput,required=False)
    class Meta:
        model=Webpage
        fields='__all__'

    def clean(self):
        e=self.cleaned_data['email']
        re=self.cleaned_data['remail']
        if e != re:
            raise forms.ValidationError('Email not matched')

    def clean_bot(self):
        bot=self.cleaned_data['bot']
        if len(bot)>0:
            raise forms.ValidationError('jhvkd')


class AccessrecordModelForm(forms.ModelForm):
    class Meta:
        model=Accessrecord
        fields='__all__'           
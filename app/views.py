from django.shortcuts import render

# Create your views here.
from app.forms import *
from app.models import *
from django.http import HttpResponse

def insert_topic_by_djForm(request):
    ETDJFO=TopicDjForm()
    d={'ETDJFO':ETDJFO}
    if request.method=='POST':
        TDJFDO=TopicDjForm(request.POST)
        if TDJFDO.is_valid():
            topic_name=TDJFDO.cleaned_data['topic_name']
            TTO=Topic.objects.get_or_create(topic_name=topic_name)
            if TTO[1]:
                return HttpResponse('Topic is Created')
            else:
                return HttpResponse('Topic is Already Present')

    return render(request,'insert_topic_by_djForm.html',d)




def insert_webpage_by_djform(request):
    EWDJFO=WebpageDjForm()
    d={'EWDJFO':EWDJFO}
    if request.method=='POST':
        WDJFDO=WebpageDjForm(request.POST)
        if WDJFDO.is_valid():
            topic_name=WDJFDO.cleaned_data['topic_name']
            TO=Topic.objects.get(topic_name=topic_name)
            name=WDJFDO.cleaned_data['name']
            url=WDJFDO.cleaned_data['url']
            email=WDJFDO.cleaned_data['email']
            TWO=Webpage.objects.get_or_create(topic_name=TO,name=name,url=url,email=email)
            if TWO[1]:
                return HttpResponse('Webpage is created')
            else:
                return HttpResponse('Webpage is Already Present')
    return render(request,'insert_webpage_by_djform.html',d)





def insert_accessrecord_by_djForm(request):
    EADJFO=AccessrecordDjForm()
    d={'EADJFO':EADJFO}
    if request.method=='POST':
        ADJFDO=AccessrecordDjForm(request.POST)
        if ADJFDO.is_valid():
            name=ADJFDO.cleaned_data['name']
            WO=Webpage.objects.get(name=name)
            author=ADJFDO.cleaned_data['author']
            date=ADJFDO.cleaned_data['date']
            address=ADJFDO.cleaned_data['address']
            TAO=Accessrecord.objects.get_or_create(name=WO,author=author,date=date,address=address)
            if TAO[1]:
                return HttpResponse('AccessRecord is Created')
            else:
                return HttpResponse('AccessRecord is Already Present')
    return render(request,'insert_accessrecord_by_djForm.html',d)
    






def insert_topic_by_modelform(request):
    ETMFO=TopicModelForm()
    d={'ETMFO':ETMFO}
    if request.method=='POST':
        TMFDO=TopicModelForm(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('Topic is Created')
        else:
            return HttpResponse('Invalid Data')
        
    return render(request,'insert_topic_by_modelform.html',d)





def insert_webpage_by_modelform(request):
    EWMFO=WebpageModelForm()
    d={'EWMFO':EWMFO}
    if request.method=='POST':
        WMFDO=WebpageModelForm(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('Webpage is Created')
        else:
            return HttpResponse('Invalid Data')
        
    return render(request,'insert_webpage_by_modelform.html',d)





def insert_accessrecord_by_modelform(request):
    EAMFO=AccessrecordModelForm()
    d={'EAMFO':EAMFO}
    if request.method=='POST':
        AMFDO=AccessrecordModelForm(request.POST)
        if AMFDO.is_valid():
            AMFDO.save()
            return HttpResponse('Accessrecord is Created')
        else:
            return HttpResponse('Invalid Data')
        
    return render(request,'insert_accessrecord_by_modelform.html',d)
    
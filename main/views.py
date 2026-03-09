from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse
import json
import socket
from .libs.word_segmentation import Segmentation
from student.forms import Data
import sys
sys.path.append("..")

# Create your views here.
def show_member_info(request):

    return render(request, 'lab_member/member_page.html' , {
        'member_name': 'result',
        'member_age': '23'
    })

def show_messager(request):
        if(request.method == 'POST'):
            print('get post')
            ### 斷詞處理
            reg = request.body.decode()
            reg = json.loads(reg)
            reg = reg['Q_Talk']
            ans = Segmentation().get_segmentation(reg)
            
            print(ans)
            ### do a storage
            
            return HttpResponse(ans)
        else:
            return render(request, 'seg.html')

def show_pie(request):
        if(request.method == 'POST'):
            print('get post')
            ### 斷詞處理
            reg = request.body.decode()
            reg = json.loads(reg)
            reg = reg['Q_Talk']
            # words,counts = Segmentation().get_pie(reg)
            words, counts = Segmentation().get_pie(Data.sen)
            # data = {
            #     'labels': words,
            #     'values': counts
            # }
            print(words)
            # print(counts)
            ### do a storage

            return HttpResponse(words)
        else:
            return render(request, 'seg.html')

def draw_pie(request, *args, **kwargs):
        if(request.method == 'POST'):
            print('get post')
            ### 斷詞處理
            reg = request.body.decode()
            reg = json.loads(reg)
            reg = reg['Q_Talk']
            # words,counts = Segmentation().get_pie(reg)
            words, counts = Segmentation().get_pie(Data.sen)
            data = {
                'labels': words,
                'values': counts
            }
            # print(words)
            # print(counts)
            ### do a storage

            return JsonResponse(data)
        else:
            return render(request, 'cg.html', {})


# show_pie 0~4
def show_pie1(request, group):
        if(request.method == 'POST'):
            print('get post')
            ### 斷詞處理
            reg = request.body.decode()
            reg = json.loads(reg)
            reg = reg['Q_Talk']
            # words,counts = Segmentation().get_pie(reg)
            words, counts = Segmentation().get_pie(Data.sen[group])
            # data = {
            #     'labels': words,
            #     'values': counts
            # }
            print(words)
            # print(counts)
            ### do a storage

            return HttpResponse(words)
        else:
            return render(request, 'seg.html')
def show_pie1(request):
        if(request.method == 'POST'):
            print('get post')
            ### 斷詞處理
            reg = request.body.decode()
            reg = json.loads(reg)
            reg = reg['Q_Talk']
            # words,counts = Segmentation().get_pie(reg)
            words, counts = Segmentation().get_pie(Data.sen[1])
            # data = {
            #     'labels': words,
            #     'values': counts
            # }
            print(words)
            # print(counts)
            ### do a storage

            return HttpResponse(words)
        else:
            return render(request, 'seg.html')
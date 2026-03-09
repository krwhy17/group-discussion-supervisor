from django.shortcuts import render
from django.http import JsonResponse
from django.http import HttpResponse
from student.forms import Data
from django.views.generic import View
from .libs.word_segmentation import Segmentation

# Create your views here.
def chart_data(request, *args, **kwargs):
    # sentence = [
    #     "受杜蘇芮颱風及外圍環流影響，易有短延時強降雨，花蓮縣地區已有局部豪雨發生，中央氣象局發布豪雨特報，今天高雄市、屏東縣、花蓮縣山區及恆春半島、台東縣、澎湖縣地區有局部大雨或豪雨；南部、宜蘭、花蓮、金門地區及南投山區有局部大雨發生的機率，提醒民眾注意雷擊及強陣風，山區請慎防坍方落石、土石流及溪水暴漲。",
    # ]
    # words,counts = cut(sentence)
    words, counts = Segmentation().get_pie(Data.sen)
    data = {
        'labels': words,
        'values': counts
    }
    return JsonResponse(data)


class IndexView(View):    
    def get(self, request, *args, **kwargs):
        return render(request, 'cg.html', {})
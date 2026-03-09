from django.shortcuts import render, redirect
import json
from main.libs.word_segmentation import Segmentation
from django.views.generic.edit import CreateView

from django.http import JsonResponse, HttpResponse
from google.cloud import speech
# from google.cloud.speech import enums
# from google.cloud.speech import types

# Create your views here.
def speech_to_text(request):
    if request.method == 'POST':
        # 从请求中获取音频文件
        audio_file = request.FILES['audio_data']

        # 初始化 Google Speech-to-Text 客户端
        client = speech.SpeechClient()

        # 准备音频数据
        # audio = types.RecognitionAudio(content=audio_file.read())
        # config = types.RecognitionConfig(
            # encoding=enums.RecognitionConfig.AudioEncoding.LINEAR16,
            # language_code='zh-CN',  # 中文
        # )

        # 调用 Google Speech-to-Text API
        response = client.recognize(config=config, audio=audio)

        # 处理响应
        transcript = ''
        for result in response.results:
            transcript += result.alternatives[0].transcript

        # 可以在此处将转录文本保存到数据库

        return JsonResponse({'transcript': transcript})

    return JsonResponse({'error': 'Invalid request'}, status=400)
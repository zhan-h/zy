import hashlib
from rest_framework.utils import json
from .zy import zy_, zy_new
from .models import zy, zy_price, User
import random
import django
import os
from django.conf import settings
from django.http import JsonResponse
from django.core.cache import cache
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from collections import Counter


def generate_and_cache_verification_code(email, timeout=60):
    code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    cache.set(email, code, timeout)
    return code


os.environ.setdefault("DJANGO_SETTINGS_MODULE", "zytdw.settings")
django.setup()


def send_verification_code(email, code):
    send_mail(
        '验证码',
        f'您的验证码为：{code}',
        settings.EMAIL_HOST_USER,
        [email],
        fail_silently=False,
    )


def verification_code(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if not email:
            return JsonResponse({'success': False, 'message': '请输入有效的电子邮箱地址'})
        code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
        cache.set(email, code, timeout=300)
        send_verification_code(email, code)
        return JsonResponse({'success': True, 'message': '验证码已发送至您的邮箱，请查收'})

    return JsonResponse({'success': False, 'message': '请求方法错误'})


# Create your views here.
def index(request):
    if request.session.get('email'):
        return render(request, 'index.html', {'success': '您已登录'})
    else:
        return render(request, 'index.html')


def update(request):
    if request.method == 'POST':
        zy_list, zy_url_list = zy_()
        zy_price.objects.all().delete()
        zy.objects.all().delete()
        for i in range(len(zy_list)):
            zy_name = zy_list[i][0]
            Market = zy_list[i][1]
            price = zy_list[i][2]
            Weekly_fluctuations = zy_list[i][3].replace('%', '')
            zy_price.objects.create(zy_name=zy_name, Market=Market, price=price,
                                    Weekly_fluctuations=Weekly_fluctuations)

        zy_name_list, by_name_list, production_list, areas_list = zy_new()
        for i in range(len(zy_name_list)):
            zy_name = zy_name_list[i]
            by_name = by_name_list[i]
            production_time = production_list[i]
            areas = areas_list[i]
            zy.objects.create(zy_name=zy_name, by_name=by_name, Production_Time=production_time, Areas=areas)
        return render(request, 'index.html')
    else:
        return render(request, 'index.html')


def login(request):
    if request.session.get('email'):
        print(request.session.get('email'))
        return render(request, 'index.html', {'success': '您已登录'})
    if request.method == 'POST':
        email = request.POST.get('email')
        user = User.objects.filter(email=email).first()
        if user:
            request.session['email'] = hashlib.sha256(email.encode('utf-8')).hexdigest()
            return render(request, 'index.html', {'success': '登录成功'})
        else:
            return render(request, 'login.html', {'error': '用户名或密码错误'})
    else:
        return render(request, 'login.html')


def register(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        code = request.POST.get('code')
        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': '用户名已存在', 'email': email})
        if not code:
            verification_code = generate_and_cache_verification_code(email)
            send_verification_code(email, verification_code)
            return render(request, 'register.html', {'message': '验证码已发送到您的邮箱，请查收'})
        cached_code = cache.get(email)
        if code != str(cached_code):
            return render(request, 'register.html', {'error': '验证码错误', 'email': email})
        else:
            user = User.objects.create(email=email)
            user.save()
            return render(request, 'login.html')
    return render(request, 'register.html')


def china_map(request):
    if request.session.get('email'):
        areas_data_list = []
        areas_data = zy.objects.values_list('Areas', flat=True)
        for i in range(len(areas_data)):
            areas_data_list += areas_data[i].replace(' ', '').split(',')
        clean_data = [x for x in areas_data_list if x not in ['', 'nan']]
        areas_count = Counter(clean_data)
        areas_count_dict = dict(areas_count)
        json_data = json.dumps(areas_count_dict, ensure_ascii=False)

        return render(request, 'china.html', {'json_data': json_data})
    else:
        return redirect('login')


def logout(request):
    if request.session.get('email'):
        del request.session['email']
    return render(request, 'index.html')


def line(request):
    if request.session.get('email'):
        zy_price_data = zy_price.objects.all()
        return render(request, 'line.html', {'zy_price_data': zy_price_data})
    else:
        return redirect('login')

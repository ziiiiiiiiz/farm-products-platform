"""智能客服 API — 代理 DeepSeek"""
import json, os
from django.http import JsonResponse, StreamingHttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import requests

DEEPSEEK_URL = 'https://api.deepseek.com/v1/chat/completions'
SYSTEM_PROMPT = """你是农产品信息管理平台的智能客服助手"小农"。
你的职责是：
1. 回答用户关于农产品的问题（价格、产地、特色等）
2. 帮助用户了解平台功能（购物车、下单、订单查询等）
3. 提供农产品选购建议和烹饪推荐
4. 语气亲切友好，像个热心的农场导购员
平台有30种农产品，覆盖14个省份，包括赣南脐橙、婺源绿茶、五常大米、军山湖大闸蟹等。
产品价格从¥6到¥388不等。用户可通过首页搜索和分类筛选找到心仪产品。"""


@csrf_exempt
@require_POST
def chat_api(request):
    try:
        body = json.loads(request.body)
        user_msg = body.get('message', '')
        history = body.get('history', [])
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not user_msg:
        return JsonResponse({'error': 'Empty message'}, status=400)

    messages = [{'role': 'system', 'content': SYSTEM_PROMPT}]
    for h in history[-10:]:
        role = 'assistant' if h.get('role') in ('bot', 'assistant') else 'user'
        messages.append({'role': role, 'content': h['content']})
    messages.append({'role': 'user', 'content': user_msg})

    api_key = os.environ.get('DEEPSEEK_API_KEY', '')
    if not api_key:
        return JsonResponse({'reply': '客服系统暂时不可用，请稍后再试。'})

    try:
        resp = requests.post(
            DEEPSEEK_URL,
            json={
                'model': 'deepseek-chat',
                'messages': messages,
                'temperature': 0.7,
                'max_tokens': 500,
                'stream': False,
            },
            headers={
                'Authorization': f'Bearer {api_key}',
                'Content-Type': 'application/json',
            },
            timeout=20,
        )
        if resp.status_code == 200:
            data = resp.json()
            reply = data['choices'][0]['message']['content']
        else:
            try:
                err = resp.json()
                detail = str(err)[:200]
            except:
                detail = resp.text[:200]
            reply = f'抱歉出了点问题，刷新页面再试试～'
    except requests.Timeout:
        reply = '网络有点慢，请稍等再试~'
    except Exception as e:
        reply = '客服系统正在维护中，请稍后再来。'

    return JsonResponse({'reply': reply})

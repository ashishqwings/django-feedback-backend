from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json, uuid
from feedbackapp.db import feedback_collection

@csrf_exempt
def feedback(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            result = feedback_collection.insert_one({
                "id": str(uuid.uuid4()),  
                "name": data.get('name'),
                "email": data.get('email'),
                "phone": data.get('phone'),
                "feedback": data.get('feedback')
            })

            return JsonResponse({
                'status': 'ok',
                'id': str(result.inserted_id)
            }, status=201)

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

    elif request.method == 'GET':
        try:
            feedbacks = list(feedback_collection.find())

            data = []
            for f in feedbacks:
                data.append({
                    'id': f.get('id'),
                    'name': f.get('name'),
                    'email': f.get('email'),
                    'phone': f.get('phone'),
                    'feedback': f.get('feedback'),
                })

            return JsonResponse({'status': 'ok', 'data': data}, status=200)

        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
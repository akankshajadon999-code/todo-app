import json
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from .services import UserService


@method_decorator(csrf_exempt, name='dispatch')
class SignupView(View):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_service = UserService()

    def post(self, request):
        data = json.loads(request.body)
        new_user = self.user_service.create_user(
            first_name=data['first_name'],
            last_name=data['last_name'],
            age=data.get('age'),
            email=data['email'],
            password=data['password']
        )
        return JsonResponse({
            'message': 'User saved!',
            'user_id': new_user.user_id
        }, status=201)


@method_decorator(csrf_exempt, name='dispatch')
class LoginView(View):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.user_service = UserService()

    def post(self, request):
        data = json.loads(request.body)
        user = self.user_service.login_user(
            email=data['email'],
            password=data['password']
        )
        if not user:
            return JsonResponse({'error': 'Invalid email or password'}, status=401)

        return JsonResponse({
            'message': 'Login successful!',
            'user_id': user.user_id,
            'first_name': user.first_name
        }, status=200)
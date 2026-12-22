import json
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from decouple import config
from django.db import IntegrityError
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from .serializers import UserSerializer
from .permissions import TeacherAllowed, IsRequestedUser


def _github_request(url, *, method='GET', data=None, access_token=None):
    headers = {
        'Accept': 'application/json',
        'User-Agent': 'Github-Classroom-Replacement-Backend',
    }
    if access_token:
        headers['Authorization'] = f'Bearer {access_token}'

    request = Request(
        url,
        data=urlencode(data).encode() if data is not None else None,
        headers=headers,
        method=method,
    )
    with urlopen(request, timeout=10) as response:
        return json.loads(response.read())


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

    def get_permissions(self):
        permission_bindings = {
            'create': [AllowAny],
            'retrieve': [IsRequestedUser | TeacherAllowed],
            'list': [TeacherAllowed],
            'update': [IsRequestedUser | TeacherAllowed],
            'partial_update': [IsRequestedUser | TeacherAllowed],
            'destroy': [IsRequestedUser | TeacherAllowed],
            'github_callback': [AllowAny],
        }

        permissions = permission_bindings.get(
            self.action, [TeacherAllowed]
        )
        return [permission() for permission in permissions]

    @action(detail=False, methods=['get'], url_path='github/callback')
    def github_callback(self, request):
        code = request.query_params.get('code')
        if not code:
            return Response(
                {'detail': 'GitHub authorization code is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        client_id = config('GITHUB_CLIENT_ID', default='') # identifies github oauth app 
        client_secret = config('GITHUB_CLIENT_SECRET', default='') # proves you are authorized to exchange codes
        if not client_id or not client_secret:
            return Response(
                {'detail': 'GitHub OAuth is not configured.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        try: 
            token_response = _github_request( 
                'https://github.com/login/oauth/access_token',
                method='POST',
                data={ # sends github this data so that we can begin auth
                    'client_id': client_id,
                    'client_secret': client_secret,
                    'code': code,
                },
            )
        except HTTPError:
            return Response(
                {'detail': 'GitHub rejected the authorization code.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        except (URLError, TimeoutError, ValueError):
            return Response(
                {'detail': 'Unable to complete GitHub authentication.'},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        access_token = (
            token_response.get('access_token')
            if isinstance(token_response, dict)
            else None
        )
        if not isinstance(access_token, str) or not access_token:
            return Response(
                {'detail': 'GitHub rejected the authorization code.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        try:
            github_user = _github_request( # retrieve github user info
                'https://api.github.com/user',
                access_token=access_token,
            )
            if not isinstance(github_user, dict):
                raise ValueError('Invalid GitHub user response')

            github_id = github_user.get('id') # gets github data through the token exchange
            github_login = github_user.get('login')
            email = github_user.get('email')
            if (
                not github_id
                or not isinstance(github_login, str)
                or not github_login
            ):
                return Response(
                    {'detail': 'GitHub returned an incomplete user profile.'},
                    status=status.HTTP_502_BAD_GATEWAY,
                )

            if not isinstance(email, str) or not email:
                github_emails = _github_request( # get email
                    'https://api.github.com/user/emails',
                    access_token=access_token,
                )
                if isinstance(github_emails, list): # if the user has multiple github emails
                    email = next(
                        (
                            item.get('email')
                            for item in github_emails
                            if isinstance(item, dict)
                            and item.get('primary')
                            and item.get('verified')
                            and isinstance(item.get('email'), str)
                            and item.get('email') # get primary, verified email
                        ),
                        None,
                    )

            if not email:
                return Response(
                    {'detail': 'A verified email address is required on GitHub.'},
                    status=status.HTTP_400_BAD_REQUEST,
                )
        except HTTPError:
            return Response(
                {'detail': 'Unable to retrieve the GitHub user profile.'},
                status=status.HTTP_502_BAD_GATEWAY,
            )
        except (URLError, TimeoutError, ValueError):
            return Response(
                {'detail': 'Unable to retrieve the GitHub user profile.'},
                status=status.HTTP_502_BAD_GATEWAY,
            )

        try:
            user = User.objects.get(github_id=str(github_id)) # creates a github user
        except User.DoesNotExist:
            github_id_text = str(github_id)
            username = github_login[:20] # limit user id to 20 chars
            if User.objects.filter(username=username).exists():
                username = (
                    f'{github_login[:max(0, 19 - len(github_id_text))]}'
                    f'_{github_id_text}'
                )

            try:
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=None,
                    github_id=github_id_text,
                )
            except IntegrityError: # db conflicts (login requests for the same github account)
                try:
                    user = User.objects.get(github_id=github_id_text)
                except User.DoesNotExist:
                    return Response(
                        {
                            'detail': (
                                'Unable to create a user for this GitHub account.'
                            )
                        },
                        status=status.HTTP_409_CONFLICT,
                    )

        refresh = RefreshToken.for_user(user) # get tokens

        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        })
import json
import secrets

from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from decouple import config
from django.db import IntegrityError
from django.http import HttpResponseRedirect

from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from rest_framework_simplejwt.tokens import RefreshToken

from .models import User
from .serializers import UserSerializer
from .permissions import TeacherAllowed, IsRequestedUser


# github api request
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

            'github_login': [AllowAny],
            'github_callback': [AllowAny],

            'metadata': [AllowAny],
        }

        permissions = permission_bindings.get(
            self.action, [TeacherAllowed]
        )

        return [permission() for permission in permissions]

    @action(detail=False, methods=['get'], url_path='github/login')
    def github_login(self, request):

        client_id = config('GITHUB_CLIENT_ID', default='')
        redirect_uri = config('GITHUB_REDIRECT_URI', default='')

        if not client_id or not redirect_uri:
            return Response(
                {'detail': 'GitHub OAuth is not configured.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        # random state value
        state = secrets.token_urlsafe(32)

        # stored state in django session
        request.session['github_oauth_state'] = state

        # build github url
        params = {
            'client_id': client_id,
            'redirect_uri': redirect_uri,
            'scope': 'read:user user:email',
            'state': state,
        }

        github_url = (
            'https://github.com/login/oauth/authorize?'
            + urlencode(params)
        )

        # redirect browser to this oauth url
        return HttpResponseRedirect(github_url)

    @action(detail=False, methods=['get'], url_path='github/callback')
    def github_callback(self, request):

        # validate oauth state
        received_state = request.query_params.get('state')
        saved_state = request.session.pop(
            'github_oauth_state', None
        )

        if (
            not saved_state
            or not received_state
            or not secrets.compare_digest(
                saved_state, received_state
            )
        ):
            print("OAuth state validation failed")
            print("Saved state exists:", bool(saved_state))
            print("Received state exists:", bool(received_state))
            
            return Response(
                {'detail': 'Invalid OAuth state.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # is authorization denied?
        if request.query_params.get('error'):
            return Response(
                {'detail': 'GitHub authorization was denied.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # get authorization code from request
        code = request.query_params.get('code')

        if not code:
            return Response(
                {'detail': 'GitHub authorization code is required.'},
                status=status.HTTP_400_BAD_REQUEST,
            )

        # environment variables that are required for oauth
        client_id = config('GITHUB_CLIENT_ID', default='')
        client_secret = config('GITHUB_CLIENT_SECRET', default='')
        redirect_uri = config('GITHUB_REDIRECT_URI', default='')

        if not client_id or not client_secret or not redirect_uri:
            return Response(
                {'detail': 'GitHub OAuth is not configured.'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE,
            )

        # get github access token with auth code
        try:
            token_response = _github_request(
                'https://github.com/login/oauth/access_token',
                method='POST',
                data={
                    'client_id': client_id,
                    'client_secret': client_secret,
                    'code': code,
                    'redirect_uri': redirect_uri,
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

        # if response successful, extract tokens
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

        # github user info
        try:
            github_user = _github_request(
                'https://api.github.com/user',
                access_token=access_token,
            )

            if not isinstance(github_user, dict):
                raise ValueError('Invalid GitHub user response')

            github_id = github_user.get('id')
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

            # receive primary email from github
            if not isinstance(email, str) or not email:
                github_emails = _github_request(
                    'https://api.github.com/user/emails',
                    access_token=access_token,
                )

                if isinstance(github_emails, list):
                    email = next(
                        (
                            item.get('email')
                            for item in github_emails
                            if isinstance(item, dict)
                            and item.get('primary')
                            and item.get('verified')
                            and isinstance(item.get('email'), str)
                            and item.get('email')
                        ),
                        None,
                    )

            # if there is no email we cannot verify
            if not email:
                return Response(
                    {
                        'detail': (
                            'A verified email address is required on GitHub.'
                        )
                    },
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

        # stringify to put in db
        github_id_text = str(github_id)

        try:
            user = User.objects.get(github_id=github_id_text)

        except User.DoesNotExist:

            username = github_login[:20]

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

            except IntegrityError:
                try:
                    user = User.objects.get(
                        github_id=github_id_text
                    )

                except User.DoesNotExist:
                    return Response(
                        {
                            'detail': (
                                'Unable to create a user for this GitHub account.'
                            )
                        },
                        status=status.HTTP_409_CONFLICT,
                    )

        # generate jwt tokens for user
        refresh = RefreshToken.for_user(user)

        refresh = RefreshToken.for_user(user)
        access = refresh.access_token

        response = HttpResponseRedirect(
            'http://localhost:3000/classes'
        )

        response.set_cookie(
            key='access_token',
            value=str(access),
            httponly=True,
            secure=False,  # True in production with HTTPS
            samesite='Lax',
            max_age=900,
        )

        response.set_cookie(
            key='refresh_token',
            value=str(refresh),
            httponly=True,
            secure=False,  # True in production with HTTPS
            samesite='Lax',
            max_age=604800,
        )

        return response
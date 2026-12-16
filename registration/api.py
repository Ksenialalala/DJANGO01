import datetime
import io

import pyotp
from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins, viewsets, pagination, serializers
from rest_framework.decorators import action
from rest_framework.response import Response
from registration.models import Profile
from .permissions import TotpRequired

from django.contrib.auth.models import User
from django.contrib.auth import logout as django_logout
from django.contrib.auth import login as django_login
from django.contrib.auth import authenticate
from django.db.models import Count, Q
from django.conf import settings
from django.http import FileResponse
from docxtpl import DocxTemplate

from .serializers import ParticipantSerializer

from registration.models import (
    Registration,
    Event,
    Location,
    Review,
    EventMaterial,
    Organizer,
    Picture
)

from registration.serializers import (
    RegistrationSerializer,
    EventSerializer,
    LocationSerializer,
    ReviewSerializer,
    EventMaterialSerializer,
    OrganizerSerializer,
    PictureSerializer
)

class ParticipantsViewSet(
    mixins.ListModelMixin,
    GenericViewSet
):
    queryset = User.objects.filter(
        profile__role=Profile.Role.participant
    ).select_related('profile')

    serializer_class = ParticipantSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        event_id = self.request.query_params.get('event')

        if event_id:
            participants_ids = Registration.objects.filter(
                event_id=event_id
            ).values_list('user_id', flat=True)

            queryset = queryset.filter(id__in=participants_ids)

        return queryset


class RegistrationsViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = Registration.objects.all()
    serializer_class = RegistrationSerializer

    def get_permissions(self):
        if self.action in ['update', 'partial_update']:
            return [TotpRequired()]

        return super().get_permissions()

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.profile.role != Profile.Role.administrator:
            queryset = queryset.filter(user=self.request.user)

        event_id = self.request.query_params.get('event')
        status = self.request.query_params.get('status')

        if event_id:
            queryset = queryset.filter(event_id=event_id)

        if status:
            queryset = queryset.filter(status=status)

        return queryset

    class StatsSerializer(serializers.Serializer):
        count = serializers.IntegerField()
        created = serializers.IntegerField()
        confirmed = serializers.IntegerField()
        cancelled = serializers.IntegerField()
        completed = serializers.IntegerField()

    @action(detail=False, methods=["GET"], url_path="stats")
    def get_stats(self, request, *args, **kwargs):
        stats = self.get_queryset().aggregate(
            count=Count("id"),
            created=Count("id", filter=Q(status="CREATED")),
            confirmed=Count("id", filter=Q(status="CONFIRMED")),
            cancelled=Count("id", filter=Q(status="CANCELLED")),
            completed=Count("id", filter=Q(status="COMPLETED"))
        )

        serializer = self.StatsSerializer(instance=stats)
        return Response(serializer.data)

    @action(detail=False, methods=["GET"], url_path="generate-word")
    def generate_word(self, request, *args, **kwargs):

        if not TotpRequired().has_permission(request, self):
            return Response(
                {"detail": "Пожалуйста, пройдите двойную аутентификацию"},
                status=403
            )

        path = settings.BASE_DIR / 'templates' / 'registration' / 'registrations.docx'
        doc = DocxTemplate(path)

        registrations = self.get_queryset().select_related('user', 'event')

        context = {
            "items": [
                {
                    "last_name": r.user.last_name if r.user else "",
                    "first_name": r.user.first_name if r.user else "",
                    "event": r.event.title if r.event else "",
                    "date": r.registration_date.strftime("%d.%m.%Y %H:%M"),
                    "status": r.get_status_display()
                }
                for r in registrations
            ]
        }

        doc.render(context)

        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)

        response = FileResponse(
            buffer,
            as_attachment=True,
            filename="Регистрации.docx"
        )

        return response



class EventsViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin, 
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    @action(detail=True, url_path='register', methods=['POST'])
    def register(self, *args, **kwargs):
        event = self.get_object()
        Registration.objects.create(
            user=self.request.user,
            event=event,
        )

        return Response()


class LocationsViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin, 
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer


class ReviewsViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin, 
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get_queryset(self):
        queryset = super().get_queryset()

        if self.request.user.profile.role == Profile.Role.administrator:
            return queryset

        queryset = queryset.filter(user=self.request.user)

        return queryset


class EventMaterialsViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin, 
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = EventMaterial.objects.all()
    serializer_class = EventMaterialSerializer


class OrganizersViewset(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin, 
    mixins.DestroyModelMixin, 
    GenericViewSet
):
    queryset = Organizer.objects.all()
    serializer_class = OrganizerSerializer

class PicturesViewset(
    mixins.CreateModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    GenericViewSet
):
    queryset = Picture.objects.all()
    serializer_class = PictureSerializer

class ProfileViewSet(GenericViewSet):
    queryset = User.objects.all()

    @action(detail=False, url_path="refresh-totp", methods=['POST'])
    def refresh_totp(self, request, *args, **kwargs):
        random_str = pyotp.random_base32()
        self.request.user.profile.totp_key = random_str
        self.request.user.profile.save()

        k = pyotp.totp.TOTP(self.request.user.profile.totp_key)

        url  = k.provisioning_uri(name=self.request.user.username, issuer_name="Система регистрации")
        return Response({
            "url": url
        })

    @action(detail=False, url_path="validate-totp", methods=["POST"])
    def validate_totp(self, request, *args, **kwargs):
        class InnerSerializer(serializers.Serializer):
            key = serializers.CharField()
        
        serializer = InnerSerializer(data=self.request.data)
        serializer.is_valid()
        
        k = pyotp.totp.TOTP(self.request.user.profile.totp_key)

        if k.verify(serializer.validated_data['key']):
            request.session["totp_activated"] = True
            request.session['totp_timeout'] = datetime.datetime.now().timestamp() + 30
            return Response({'status': 'ok'})

        request.session["totp_activated"] = False
        return Response({'status': 'resticted'})

    @action(detail=False, url_path="me", methods=['GET'])
    def get_me(self, request, *args, **kwargs):
        data={
            'is_authenticated': self.request.user.is_authenticated
        }

        if self.request.user.is_authenticated:
            data.update({
                "username": self.request.user.username,
                "id": self.request.user.id,
                "role": self.request.user.profile.role
            })


        return Response(data=data)

    @action(detail=False, url_path="logout", methods=['POST'])
    def logout(self, *args, **kwargs):
        django_logout(self.request)

        return Response()

    @action(detail=False, url_path="login", methods=['POST'])
    def login(self, *args, **kwargs):
        username = self.request.data['username']
        password = self.request.data['password']

        success = False
        starus_code = 403

        user = authenticate(username=username, password=password)
        if user:
            success = True
            starus_code = 200
            django_login(self.request, user)

        return Response({
            'success': success
        }, status=starus_code)
    #me
    #login
    #logout

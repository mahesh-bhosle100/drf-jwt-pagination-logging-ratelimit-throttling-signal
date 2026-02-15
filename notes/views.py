from rest_framework import generics, permissions
from .models import Note
from .serializers import NoteSerializer
from rest_framework.pagination import PageNumberPagination
from django.utils import timezone
from datetime import timedelta
from rest_framework.exceptions import ValidationError


# class NotePagination(PageNumberPagination):
#     page_size = 2

class NotePagination(PageNumberPagination):
    page_size = 2
    page_size_query_param = 'size'
    max_page_size = 10


class NoteListCreateView(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = NotePagination
    
    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        user = self.request.user
        
        one_hour_ago = timezone.now() - timedelta(hours=1)
        
        notes_count = Note.objects.filter(
            user=user,
            created_at__gte=one_hour_ago
        ).count()

        if notes_count >= 5:
            raise ValidationError("You can only create 5 notes per hour.")

        serializer.save(user=user)


class NoteDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = NotePagination
    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)




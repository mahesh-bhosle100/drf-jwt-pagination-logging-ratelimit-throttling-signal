from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfileSerializer

@api_view(['GET', 'POST', 'PUT'])
@permission_classes([IsAuthenticated])
def profile_view(request):

    user = request.user

    if request.method == 'GET':
        profile = Profile.objects.filter(user=user).first()
        if not profile:
            return Response({"message": "Profile not created"})
        serializer = ProfileSerializer(profile)
        return Response(serializer.data)

    if request.method == 'POST':
        if Profile.objects.filter(user=user).exists():
            return Response({"error": "Profile already exists"})
        serializer = ProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=user)
            return Response(serializer.data)
        return Response(serializer.errors)

    if request.method == 'PUT':
        profile = Profile.objects.filter(user=user).first()
        if not profile:
            return Response({"error": "Profile not found"})
        serializer = ProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)

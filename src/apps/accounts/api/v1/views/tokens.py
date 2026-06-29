from rest_framework import exceptions, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.accounts.api.v1.serializers.tokens import RetrieveTokenSerializer
from apps.accounts.services.tokens import RetrieveTokenService


class RetrieveTokenAPIView(APIView):
    permission_classes = (permissions.AllowAny,)

    def post(self, request, *args, **kwargs):
        serializer = RetrieveTokenSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        try:
            tokens = RetrieveTokenService().retrieve(**serializer.validated_data)
        except RuntimeError as e:
            raise exceptions.ValidationError({"status": "fail", "reason": str(e)})
        return Response(tokens, status=status.HTTP_200_OK)

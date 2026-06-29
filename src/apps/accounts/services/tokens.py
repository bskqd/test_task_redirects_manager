from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class RetrieveTokenService:
    def retrieve(self, username: str, password: str) -> dict:
        user = authenticate(username=username, password=password)
        if not user:
            raise RuntimeError("Invalid credentials")
        refresh = RefreshToken.for_user(user)
        return {"access": str(refresh.access_token), "refresh": str(refresh)}

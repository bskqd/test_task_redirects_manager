from rest_framework.routers import SimpleRouter

from apps.urls.api.v1.views.redirect_rules import RedirectRulesViewSet

router = SimpleRouter(trailing_slash=False)
router.register("", RedirectRulesViewSet, basename="redirect-rule")

urlpatterns = router.urls

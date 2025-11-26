from rest_framework.routers import DefaultRouter
from .views import JobPostingViewSet, CandidateViewSet

router = DefaultRouter()
router.register(r'jobs', JobPostingViewSet, basename='job')
router.register(r'candidates', CandidateViewSet, basename='candidate')

urlpatterns = router.urls

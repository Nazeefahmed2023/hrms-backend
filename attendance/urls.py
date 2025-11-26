from rest_framework.routers import DefaultRouter
from .views import AttendanceViewSet, LeaveViewSet

router = DefaultRouter()
router.register(r'attendance', AttendanceViewSet, basename='attendance')
router.register(r'leaves', LeaveViewSet, basename='leave')

urlpatterns = router.urls

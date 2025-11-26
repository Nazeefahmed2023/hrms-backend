from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet, DepartmentViewSet, RoleViewSet

router = DefaultRouter()
router.register(r'', EmployeeViewSet, basename='employee')
router.register(r'departments', DepartmentViewSet, basename='department')
router.register(r'roles', RoleViewSet, basename='role')

urlpatterns = router.urls

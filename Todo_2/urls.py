from rest_framework.routers import DefaultRouter
from Todo_2.views import TodoViewSet
from django.urls import path



router = DefaultRouter()
router.register(r'todos', TodoViewSet, basename='todo')

urlpatterns = router.urls


from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Todo API",
        default_version='v2',
        description="API documentation for the Todo application",

contact=openapi.Contact(email="innocentamehameh@gmail.com"),

license=openapi.License(name="BSD license"),
    ),

    public=True,
    permission_classes=(permissions.AllowAny,),

)


urlpatterns += [
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    path('swagger.json', schema_view.without_ui(cache_timeout=0), name='schema-json'),
]
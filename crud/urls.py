from . import views
from django.urls import path
from rest_framework import routers

router=routers.DefaultRouter()
router.register('InputViewSet',views.InputViewSet)
router.register('relationshipViewSet',views.relationshipViewSet)
urlpatterns=router.urls

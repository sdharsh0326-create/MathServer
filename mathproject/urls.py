from django.contrib import admin  # type: ignore[reportMissingModuleSource]
from django.urls import path  # type: ignore[reportMissingModuleSource]
from mathapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('areaofsurface/',views.surfacearea,name="areaofsurface"),
    path('',views.surfacearea,name="areaofsurfaceroot")
]

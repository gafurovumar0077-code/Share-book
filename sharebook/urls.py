from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import*
router = DefaultRouter()
router.register('', CreateCategory)

urlpatterns = [
    path("", urls, name="all_urls"),
    path("category/", include(router.urls), name="Create_category"),
    path("create_book/", CreateBooks.as_view(), name="create book"),
    path("update_book/<int:pk>", UpdateBookss.as_view(), name="Update book"),
    path("create_share/", CreateShowShare.as_view(), name="CreateShowShare"),
    path("update_share/<int:pk>", UpdateDeleteShare.as_view(), name="UpdateDeleteShare")
]
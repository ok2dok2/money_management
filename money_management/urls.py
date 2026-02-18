from django.urls import path
from .views import IndexView

urlpatterns = [
    # ここは既に 'shop/' の中に入っている前提なので、空文字 '' でOK
    path('', IndexView.as_view(), name='product_list'),
]
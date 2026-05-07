from django.urls import path

from .views import casos, lista, novo, detalhe

app_name= 'casos'

urlpatterns = [
    path('', casos, name='casos'),
    path('lista/', lista, name='lista'),
    path('novo/', novo, name='novo'),
    path('detalhe/', detalhe, name='detalhe'),
]
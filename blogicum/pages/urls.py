from django.urls import path
from .views import AboutView, RulesView

app_name = 'pages'

handler404 = 'pages.views.page_not_found'

urlpatterns = [
    path('about/', AboutView.as_view(), name='about'),
    path('rules/', RulesView.as_view(), name='rules'),
]

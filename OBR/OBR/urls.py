from django.urls import path, include
urlpatterns = [
    path('home/', include('home.urls')),
    path('score/', include('score.urls')),
    path('equipes/', include('equipes.urls')),
    path('accounts/', include('django.contrib.auth.urls'), name='login'),
]

from django.urls import path
from . import views
from django.conf.urls.static import static
from twinkyproject import settings
urlpatterns = [
    path('',views.main,name='main'),
    path('login',views.login,name='login'),
    path('signup',views.signup,name='signup'),
    path('about',views.about,name='about'),
    path('videos',views.videos,name='videos'),
    path('profile',views.profile,name='profile'),
    path('post',views.post,name='post'),
    path('terms',views.terms,name='terms'),
    path('posts',views.posts,name='posts'),
    path('paintings',views.paintings,name='paintings'),
    path('logout',views.logout,name='logout'),
    path('forgotpwd',views.forgotpwd,name='forgotpwd'),
    path('bank_details',views.bank_details,name='bank_details'),
    path('buy/<str:semail>/<str:pid>', views.buy, name='buy'),
    path('vieworders',views.vieworders,name='vieworders'),
]+ static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    

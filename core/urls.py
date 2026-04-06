from django.contrib import admin
from django.urls import path, include  # ПРОВЕРЬ: include должен быть импортирован!
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 1. Панель управления (уже работает у тебя)
    path('admin/', admin.site.urls),
    
    # 2. ПОДКЛЮЧЕНИЕ ТВОЕГО ПРИЛОЖЕНИЯ
    # Эта строка говорит Django: "Все запросы, которые не начинаются с admin/, 
    # ищи в файле iq_test/urls.py"
    path('', include('iq_test.urls')),
]

# Настройка для отображения картинок (SVG) во время разработки
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
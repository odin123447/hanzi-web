from django.urls import path
from . import views

app_name = 'xiaozhuan22'

urlpatterns = [
    path('get_subset_font/', views.get_subset_font, name='get_subset_font'),
    path('UI', views.UI, name="UI"),
    path('convert', views.convert, name='convert'),
    path('historyUI', views.historyUI, name="historyUI"),
    path('delete', views.delete_history, name="delete"),
    path('export-word', views.export_word, name='export_word'),
    path('extract-document', views.extract_document, name='extract_document'),
    path('speak', views.speak_page, name='speak'),
]
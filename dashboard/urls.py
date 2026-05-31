from django.urls import path
from .views import (
    inicio, reporte_mensual, exportar_ventas_excel, dashboard_comparativo,
    vista_anova, mercado_tiempo_real, chatbot_api,
)

urlpatterns = [
    path('', inicio, name='inicio'),
    path('reportes/mensual/', reporte_mensual, name='reporte_mensual'),
    path('exportar/excel/', exportar_ventas_excel, name='exportar_ventas_excel'),
    path('comparativo/', dashboard_comparativo, name='dashboard_comparativo'),
    path('anova/', vista_anova, name='vista_anova'),
    path('mercado/', mercado_tiempo_real, name='mercado_tiempo_real'),
    path('chatbot/', chatbot_api, name='chatbot_api'),
]

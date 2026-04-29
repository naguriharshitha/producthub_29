from django.urls import path
from . import views
from .views import generate_quote
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('', views.login_view, name='login'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('add-user/', views.add_user, name='add_user'),
    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('edit-user/<int:user_id>/', views.edit_user, name='edit_user'),
    path('finance-dashboard/', views.finance_dashboard, name='finance_dashboard'),
    path('management-dashboard/', views.management_dashboard, name='management_dashboard'),
    path('start-call/', views.start_call, name='start_call'),
    path('chat/', views.chat_view, name='chat'),
    path('save-response/', views.save_response, name='save_response'),
    path('quotes/', views.recent_quotes, name='recent_quotes'),
    path('inventory/', views.inventory, name='inventory'),
    path('current-stock/', views.current_stock, name='current_stock'),
    path('items-ordered/', views.items_ordered, name='items_ordered'),
    path('product-catalog/', views.product_catalog, name='product_catalog'),
    path('delivery-status/', views.delivery_status, name='delivery_status'),
    path('finance-dashboard/', views.finance_dashboard, name='finance_dashboard'),
    path('sales-dashboard/', views.sales_dashboard, name='sales_dashboard'),

    path('call-a/', views.call_a_dashboard, name='call_a_dashboard'),
    path('call-b/', views.call_b_dashboard, name='call_b_dashboard'),

    path('start-call-a/', views.start_call_a, name='start_call_a'),
    path("edit-call-a/<int:id>/", views.edit_call_a, name="edit_call_a"),
    path('search-quotes/', views.search_quotes, name='search_quotes'),

    path('start-call-b/', views.start_call_b, name='start_call_b'),
    path('edit-call-b/', views.edit_call_b, name='edit_call_b'),
    path('search-ocf/', views.search_ocf, name='search_ocf'),
    path('order-pipeline/', views.order_pipeline, name='order_pipeline'),
    path("finance-dashboard/", views.finance_dashboard, name="finance_dashboard"),
    path("save-chat/", views.save_chat),
    path("calla-dashboard/", views.calla_dashboard),
    path("update-calla/<int:id>/", views.update_calla, name="update_calla"),
    path("calla-records/", views.calla_records, name="calla_records"),
    path("update-status/<int:id>/", views.update_status),
    path("save-chat/", views.save_chat, name="save_chat"),
    path("search-quotes/", views.search_quotes, name="search_quotes"),
    path("download-quote/<str:name>/", views.download_quote, name="download_quote"),
    path('start-call-b/', views.start_call_b, name='start_call_b'),
    path('check-customer/', views.check_customer, name='check_customer'),
    path('save-call-b/', views.save_call_b, name='save_call_b'),
    path('start-call-b/', views.start_call_b, name='start_call_b'),
    path('save-call-b/', views.save_call_b, name='save_call_b'),
    path('check-customer/', views.check_customer, name='check_customer'),
    path('edit-call-b/', views.edit_call_b, name='edit_call_b'),
    path('search-ocf/', views.search_ocf, name='search_ocf'),
    path("generate-ocf/", views.generate_ocf, name="generate_ocf"),
    path("search-ocf/", views.search_ocf, name="search_ocf"),
    path("edit-call-b/", views.edit_call_b, name="edit_call_b"),
    path("edit-call-b-form/<int:id>/", views.edit_call_b_form, name="edit_call_b_form"),
    path('download-ocf/<int:id>/', views.download_ocf, name='download_ocf'),
    path('product-catalog/', views.product_catalog, name='product_catalog'),
    path('product-catalog/<str:series>/', views.product_series, name='product_series'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
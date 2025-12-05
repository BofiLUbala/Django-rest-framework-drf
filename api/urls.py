# urls.py (app level)
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Instantiate router
router = DefaultRouter()
router.register('EmployeeViewSet', views.EmployeeViewSet, basename='EmployeeViewSet')
router.register('EmployeeModelViewset', views.EmployeeModelViewset, basename='EmployeeModelViewset')

urlpatterns = [
    # Student endpoints
    path('api/v1/student/', views.stendentViews, name='student-api'),
    path('api/v1/student/<int:pk>/', views.studentViewsDetail, name='studentViewsDetail'),

    # Class-based views
    path('api/v1/employee/', views.employeeViews.as_view(), name='employee-api'),
    path('api/v1/employee/<int:pk>/', views.employeeViewsDetail.as_view(), name='employee-detail-api'),

    # Generic views with mixins
    path('api/v1/employee-generic/', views.EmployeeMixinView.as_view(), name='employee-generic-api'),
    path('api/v1/employee-generic/<int:pk>/', views.EmployeeMixinViewDetail.as_view(), name='employee-generic-detail-api'),

    # Generic list and create
    path('api/v1/employee-list/', views.EmployeeGnetic.as_view(), name='EmployeeGnetic'),
    path('api/v1/employee-list-create/', views.listCreateApiView.as_view(), name='listCreateApiView'),

    # Generic retrieve, update, destroy
    path('api/v1/employee-detail/<int:pk>/', views.GenricsEmployeDetail.as_view(), name='GenricsEmployeDetail'),
    path('api/v1/employee-combined/<int:pk>/', views.genericsCobineEmployeeDetail.as_view(), name='genericsCobineEmployeeDetail'),

    # ViewSet routes
    path('api/v1/', include(router.urls)),
    
    path('blog/',views.BlogView.as_view(),name='blog'),
    path('comment/',views.CommentView.as_view(), name='comment'),
    path('comment/<int:pk>/',views.CommentDetail.as_view(),name='comment'),
    path('blog/<int:pk>/',views.BlogDetail.as_view(),name="blog")
    
]
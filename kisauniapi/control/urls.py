from django.urls import path
from . import views

urlpatterns = [
    # auth
    path("login/", views.admin_login, name="admin_login"),
    path("logout/", views.admin_logout, name="admin_logout"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # members
    path("members/", views.member_list, name="member_list"),
    path("members/add/", views.member_create, name="member_create"),
    path("members/<int:pk>/edit/", views.member_update, name="member_update"),
    path("members/<int:pk>/delete/", views.member_delete, name="member_delete"),

    # dependents
    path("dependents/", views.dependent_list, name="dependent_list"),
    path("dependents/add/", views.dependent_create, name="dependent_create"),
    path("dependents/<int:pk>/edit/", views.dependent_update, name="dependent_update"),
    path("dependents/<int:pk>/delete/", views.dependent_delete, name="dependent_delete"),

    # documents
    path("documents/", views.document_list, name="document_list"),
    path("documents/add/", views.document_create, name="document_create"),
    path("documents/<int:pk>/delete/", views.document_delete, name="document_delete"),

    # governance leaders
    path("leaders/", views.leader_list, name="leader_list"),
    path("leaders/add/", views.leader_create, name="leader_create"),
    path("leaders/<int:pk>/edit/", views.leader_update, name="leader_update"),
    path("leaders/<int:pk>/delete/", views.leader_delete, name="leader_delete"),
    
    #events
    path("event/", views.event_list, name="event_list"),
    path("event/add/", views.event_create, name="event_create"),
    path("event/<int:pk>/edit/", views.event_update, name="event_update"),
    path("event/<int:pk>/delete/", views.event_delete, name="event_delete"),
    
    #Constitution
    path("constitution/", views.constitution_list, name="constitution_list"),
    path("constitution/add/", views.constitution_create, name="constitution_create"),
    path("constitution/<int:pk>/edit/", views.constitution_update, name="constitution_update"),
    path("constitution/<int:pk>/delete/", views.constitution_delete, name="constitution_delete"),
    
    #News
    path("news/", views.news_list, name="news_list"),
    path("news/add/", views.news_create, name="news_create"),
    path("news/<int:pk>/edit/", views.news_update, name="news_update"),
    path("news/<int:pk>/delete/", views.news_delete, name="news_delete"),
    
    #welfare
    path("welfare/", views.welfare_distribution, name="welfare_distribution"),
    path("welfare/add/", views.welfare_create, name="welfare_create"),
    path("welfare/<int:pk>/edit/", views.welfare_update, name="welfare_update"),
    path("welfare/<int:pk>/delete/", views.welfare_delete, name="welfare_delete"),
    
    #SliderImages
    path("sliders/", views.slider_list, name="slider_list"),
    path("sliders/add/", views.slider_create, name="slider_create"),
    path("sliders/<int:pk>/edit/", views.slider_update, name="slider_update"),
    path("sliders/<int:pk>/delete/", views.slider_delete, name="slider_delete"),
]


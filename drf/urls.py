from django.urls import path,include
from .views import (test2,all_subjects,subject,all_study_sessions,study_session,
                    total_time_study_session,search_session_by_date,total_time_all_subjects,
                    all_study_sessions_pagination,study_session_query_params,TotalTimeAllSubjectsSync,
                    third_party_api,get_total_sessions)
from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet,StudySessionViewSet

router = DefaultRouter()
router.register(r"subjects",SubjectViewSet,basename="subject")

router_ss = DefaultRouter()
router_ss.register(r"StudySessions",StudySessionViewSet,basename="StudySessions")

urlpatterns = [
    path("test2/",test2),
    path("all-subjects/",all_subjects,name="all-subjects"),
    path('single-subject/<int:id>/',subject,name="single-subject"),
    path('all-study-sessions/',all_study_sessions,name="all-study-sessions"),
    path('study-session/<int:id>/',study_session,name="study-session"),
    path('study-session-total-time/<int:id>/',total_time_all_subjects,name="study-session-total-time"),
    path('search-session-by-date/<str:date>/',search_session_by_date,name="search-session-by-date"),
    path('pagination-example/',all_study_sessions_pagination),
    path('',include(router.urls)),
    path('',include(router_ss.urls)),
    path('study-sessions/',study_session_query_params),
    path('total-time-all-subjects-async',TotalTimeAllSubjectsSync.as_view(),name="total-time-all-subjects-async"),
    path('third-party-api/',third_party_api,name="third-party-api"),
    path('total-sessions-per-day/',get_total_sessions,name="total-sessions-per-day")
]


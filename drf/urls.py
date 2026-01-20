from django.urls import path,include
from .views import (test2,all_subjects,subject,all_study_sessions,study_session,
                    total_time_study_session,search_session_by_date,
                    all_study_sessions_pagination,study_session_query_params)
from rest_framework.routers import DefaultRouter
from .views import SubjectViewSet,StudySessionViewSet

router = DefaultRouter()
router.register(r"subjects",SubjectViewSet,basename="subject")

router_ss = DefaultRouter()
router_ss.register(r"StudySessions",StudySessionViewSet,basename="StudySessions")

urlpatterns = [
    path("test2/",test2),
    path("all-subjects/",all_subjects,name="all-subjects"),
    path('single-subject/<int:id>/',subject),
    path('all-study-sessions/',all_study_sessions,name="all-study-sessions"),
    path('study-session/<int:id>/',study_session),
    path('study-session-total-time/<int:id>/',total_time_study_session),
    path('search-session-by-date/<str:date>/',search_session_by_date),
    path('pagination-example/',all_study_sessions_pagination),
    path('',include(router.urls)),
    path('',include(router_ss.urls)),
    path('study-sessions/',study_session_query_params)

]


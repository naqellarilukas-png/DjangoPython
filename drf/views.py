from django.shortcuts import render
#from django.contrib.auth.models import Group, User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from core.models import Subject,StudySession
from .serializers import SubjectSerializer,StudySessionSerializer
from datetime import datetime
from .Pagination import StudySessionPagination
from rest_framework import viewsets
from adrf.views import APIView
from asgiref.sync import sync_to_async
import requests
import pandas as pd
from pathlib import Path

# Create your views here.
@api_view(["GET"])
def test2(request):
    return Response({"message:response"})

@api_view(["GET","POST"])
def all_subjects(request):
    if request.method == "GET":
        #breakpoint()
        qs = Subject.objects.all()
        serializer = SubjectSerializer(qs,many=True)
        return Response(serializer.data)
    
    if request.method == "POST":
        serializer = SubjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

@api_view(["GET","POST"])
def subject(request,id):
    try:
        if request.method == "GET":
            qs = Subject.objects.get(id=id)
            serializer = SubjectSerializer(qs,many=False)
            return Response(serializer.data)
    
        if request.method == "POST":
            serializer = SubjectSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        
    except Exception as e:
        return Response({"error":e},status=500)

@api_view(["GET","POST"])
def all_study_sessions(request):
    
    if request.method == "GET":
        qs = StudySession.objects.all()
        serializer = StudySessionSerializer(qs,many=True)
        return Response(serializer.data)
    
    if request.method == "POST":
        serializer = StudySessionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["GET"])
def study_session_query_params(request):
    if request.method == "GET":
        subject_id = request.GET.get("subject_id",None)
        if subject_id:
            study_session = StudySession.objects.filter(subject__id=subject_id)
            serializer = StudySessionSerializer(study_session,many=True)
            return Response(serializer.data)
        
        duration_min = request.GET.get("duration_minutes",None)
        if duration_min:
            study_session = StudySession.objects.filter(duration_minutes__lte=duration_min)
            serializer = StudySessionSerializer(study_session,many=True)
            return Response(serializer.data)

        start_date=request.GET.get("start_date",None)
        end_date = request.GET.get("end_date",None)
        if start_date and end_date:
            start = datetime.fromisoformat(start_date)
            end = datetime.fromisoformat(end_date)
            study_session = StudySession.objects.filter(datetime__gte=start,
                                                        datetime__lte=end)
            serializer = StudySessionSerializer(study_session,many=True)
            return Response(serializer.data)
        
        date_string = request.GET.get("date",None)
        if date_string:
            if date_string.startswith("-"):
                new_date = date_string.replace("-","",1)
                date = datetime.strptime(new_date,'%Y-%m-%d')
                study_session = StudySession.objects.filter(datetime__lte=date).order_by("-datetime")
                serializer_desc = StudySessionSerializer(study_session,many=True)
                return Response(serializer_desc.data)
            
            date = datetime.strptime(date_string,'%Y-%m-%d')
            study_session = StudySession.objects.filter(datetime__gte=date).order_by("datetime")
            serializer_asc = StudySessionSerializer(study_session,many=True)
            return Response(serializer_asc.data)
        
        """ordering = request.GET.get("order",None)
        if date_string and ordering:
            date = datetime.fromisoformat(date_string)
            if ordering == "asc":
                study_session = StudySession.objects.filter(datetime__gte=date)
                serializer = StudySessionSerializer(study_session,many=True)
                return Response(serializer.data)
            
            if ordering == "desc":
                study_session = StudySession.objects.filter(datetime__lte=date)
                serializer = StudySessionSerializer(study_session,many=True)
                return Response(serializer.data)"""
        
        #metoda instruktori
        """
        ordering = request.GET.get("ordering", None)
        if ordering:
            if ordering.startswith("-"):
                try:
                    date_obj = datetime.fromisoformat(ordering[1:])
                except ValueError:
                    return Response({"error":"Invalid string"})
                qs = StudySession.objects.all().filter(datetime__lte=date_obj).order_by("-datetime")
                serializer = StudySessionSerializer(qs, many=True)
                return Response(serializer.data)
            else:
                try:
                    date_obj = datetime.fromisoformat(ordering)
                except ValueError:
                    return Response({"error":"Invalid string"})
                qs = StudySession.objects.all().filter(datetime__gte=date_obj).order_by("datetime")
                serializer = StudySessionSerializer(qs, many=True)
                return Response(serializer.data)"""

        
        


@api_view(["GET"])
def all_study_sessions_pagination(request):
    """if request.method == "GET":
        qs = StudySession.objects.select_related("subject").all()
        paginator = StudySessionPagination()
        page = paginator.paginate_queryset(qs,request)
        serializer = StudySessionSerializer(page,many=True)
        return paginator.get_paginated_response(serializer.data)
    return Response({"Error":"Method not allowed"})"""
    
    if request.method == "GET":
        subject_id = request.GET.get("subject_id",None)
        if subject_id:
            study_session = StudySession.objects.all().filter(subject__id=subject_id)
            paginator = StudySessionPagination()
            page = paginator.paginate_queryset(study_session,request)
            serializer = StudySessionSerializer(page,many=True)
            return paginator.get_paginated_response(serializer.data)

        duration_min = request.GET.get("duration_minutes",None)
        if duration_min:
            study_session = StudySession.objects.filter(duration_minutes__lte=duration_min)
            paginator = StudySessionPagination()
            page = paginator.paginate_queryset(study_session,request)
            serializer = StudySessionSerializer(page,many=True)
            return paginator.get_paginated_response(serializer.data)
        
        start_date=request.GET.get("start_date",None)
        end_date = request.GET.get("end_date",None)
        if start_date and end_date:
            start = datetime.fromisoformat(start_date)
            end = datetime.fromisoformat(end_date)
            study_session = StudySession.objects.filter(datetime__gte=start,
                                                        datetime__lte=end)
            paginator = StudySessionPagination()
            page = paginator.paginate_queryset(study_session,request)
            serializer = StudySessionSerializer(page,many=True)
            return paginator.get_paginated_response(serializer.data)


@api_view(["GET","POST"])
def study_session(request,id):
    if request.method == "GET":
        st_session = StudySession.objects.get(id=id)
        serializer = StudySessionSerializer(st_session,many=False)
        return Response(serializer.data)

    if request.method == "POST":
        serializer = StudySessionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])    
def total_time_study_session(request,id):
    if request.method == "GET":
        try:
            subject = Subject.objects.get(id=id)
        except Exception as e:
            return Response({"Error":"Subject not found"})
        
        st_session = StudySession.objects.filter(subject=subject)
        serializer = StudySessionSerializer(st_session,many=True)
        total_time = sum(session["duration_minutes"] for session in serializer.data)
        
        return Response({"subject":id,"Total duration":total_time})

@api_view(["GET"])
def total_time_all_subjects(request):
    if request.method == "GET":
        subject_qs = Subject.objects.all()
        list1=[]
        for subject in subject_qs:
            study_sessions = StudySession.objects.filter(subject=subject)
            total_time = sum(session.duration_minutes for session in study_sessions)
            dict1 = {"id":subject.id,"Total Time":total_time}
            list1.append(dict1)
        return Response(list1)
        #[{{"id":1},{"total time":120}},{{"id":2},{"total time":140}}]
        #[{1:120},{2:80}]

@api_view(["GET"])
def search_session_by_date(request,date):
    #YYYY
    if request.method == "GET":
        date_search = datetime.fromisoformat(date)
        try:
            st_session = StudySession.objects.filter(datetime__year=date_search.year,
                                                     datetime__month=date_search.month,
                                                     datetime__day=date_search.day)

        except Exception as e:
            return Response({"Error":"Session not found"},status=404)

        serializer = StudySessionSerializer(st_session,many=True)
        return Response(serializer.data)
    return Response(serializer.errors,status=500)

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer

class StudySessionViewSet(viewsets.ModelViewSet):
    queryset = StudySession.objects.all()
    serializer_class = StudySessionSerializer

class TotalTimeAllSubjectsSync(APIView):
    async def get(self,request):
        if request.method == "GET":
            subject_qs = Subject.objects.all()
            list1=[]
            breakpoint()
            async for subject in subject_qs:
                study_sessions = StudySession.objects.filter(subject=subject)
                total_time = 0
                async for session in study_sessions:
                    total_time += session.duration_minutes
                dict1 = {"id":subject.id,"Total Time":total_time}
                list1.append(dict1)
            return Response(list1)
            
        
        """subjects = await sync_to_async(list)(Subject.objects.all())
        result = []
        for subject in subjects:
            # get sessions for this subject
            sessions = await sync_to_async(list)(
                StudySession.objects.filter(subject=subject)
            )
            total_time = sum(session.duration_minutes for session in sessions)
            result.append({
                "id": subject.id,
                "Total Time": total_time
            })
        return Response(result)"""

@api_view(["POST"])
def third_party_api(request):
    if request.method == "POST":
        name = request.data.get("name")
        #breakpoint()
        response=requests.get("https://api.agify.io/",
                              params={"name":name},
                              timeout=10)
        description = f"count: ,{response.json()["count"]},age: {response.json()["age"]}"
        subject = Subject.objects.create(name=name,description=description)
        serializer = SubjectSerializer(subject,many=False)
        return Response(serializer.data)
    
@api_view(["GET"])
def get_total_sessions(request):
    """if request.method == "GET":  
        ss_qs = StudySession.objects.all()
        total_sessions=0
        total_minutes=0
        for ss in ss_qs:
            total_sessions+=1
            total_minutes+=ss.duration_minutes
            sessions_per_day = {
                str(ss.datetime):total_sessions,
            }
        
        avg_session_minutes = total_minutes/total_sessions
        dict1={"total sessions":total_sessions,"Total minutes":total_minutes,
               "Average study session minutes": avg_session_minutes,"Study sessions per day":sessions_per_day}
        return Response(dict1)"""
    
    ss_qs = StudySession.objects.all().values(
        "id","subject","datetime","duration_minutes","notes"
    )
    if not ss_qs.exists():
        return Response("No study session found")
    
    df = pd.DataFrame.from_records(ss_qs)
    df["datetime"] = pd.to_datetime(df["datetime"])
    df["date"] = df["datetime"].dt.date
    total_sessions = len(df)
    total_minutes = df["duration_minutes"].sum()
    average_session_minutes = df["duration_minutes"].mean()
    sessions_per_day = (
        df.groupby("date").agg(
            sessions_count=("id", "count"),
            total_minutes=("duration_minutes", "sum"),
            average_minutes=("duration_minutes", "mean")
        )
    )
    # kthe date si string (JSON-safe)
    sessions_per_day = sessions_per_day.index.astype(str)
    #out_dir = Path("exports")
    #out_file = out_dir / "Total-sessions-per-day.csv"
    #session_per_day.to_csv(out_file)
    response_data = {
        "total_sessions": total_sessions,
        "total_minutes": total_minutes,
        "avg_session_minutes": average_session_minutes,
        "sessions_per_day": sessions_per_day.to_dict(orient="index")
    }
    return Response(response_data)
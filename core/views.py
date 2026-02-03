from django.shortcuts import render
from django.http import JsonResponse
from .models import Subject,StudySession
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime,date

# Create your views here.
def test_view(request):
    return JsonResponse({"message":"View is working"})

def subject_list(request):
    if request.method == "GET":
        #breakpoint()
        subject_qs = Subject.objects.all().values("id","name","description")#db return a query set
        subjects = list(subject_qs)
        return JsonResponse(subjects,safe=False)
    return JsonResponse({"Error":"Method not allowed"})

@csrf_exempt    
def subject(request,numri):
    if request.method == "GET":
        subject = Subject.objects.get(id=numri)#objekti i pare qe id e ka te njejte me id e dhene
        subject_dict = {
            "id":subject.id,
            "name":subject.name,
            "description":subject.description
        }
        return JsonResponse(subject_dict,safe=False)
    
    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error":"Invalid JSON"},status=400)
        
        name = data.get("name")
        description = data.get("description","")
        # Duhet krijuar objekti ne db
        subject = Subject.objects.create(name=name,description=description)
        return JsonResponse({"message":"Subject was created succesfully"})
    
    if request.method == "PATCH":
        #try:
         #   subject = Subject.objects.get(id=numri)
        #except Subject.DoesNotExist:
         #   return JsonResponse({"Error":"Subject not found"},status=400)
        
        try:
            data = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"Error":"Invalid JSON"},status=400)
        # Marrim te dhenat nga requesti (id, name, description)
        name = data.get("name")
        description = data.get("description","")
        # Duhet marr objekti nga db me id
        subject = Subject.objects.get(id=numri)
        # Duhet ndryshuar name dhe description
        if name:
            subject.name = name
        
        if description:
            subject.description = description
        # Duhet ber save objekti ne db
        subject.save()#reflektohen ndryshimet ne DB
        # return successful message, Old dhe new
        return JsonResponse({"message":"Object Updated Succesfully"})

    if request.method == "DELETE":
        subject = Subject.objects.get(id=numri)
        if subject:
            subject.delete()
            return JsonResponse({"message":"Deleted successfully"})
        return JsonResponse({"error":"Object not deleted"})

    return JsonResponse({"Error":"Method not allowed"})

"""def studySession_list(request):
    if request.method == "GET":
        session_qs = StudySession.objects.all().values("id","subject",
                                                       "datetime","duration_minutes","notes")#db return a query set
        ss_list = []
        for ss in session_qs:
            subject = Subject.objects.get(id=ss.get("subject"))
            ss["subject"] = subject.name
            ss_list.append(ss)
        return JsonResponse(ss_list,safe=False)
    return JsonResponse({"Error":"Method not allowed"})"""
def studySession_list(request):
    if request.method == "GET":
        sessions = StudySession.objects.select_related("subject")

        ss_list = []
        for ss in sessions:
            ss_list.append({
                "id": ss.id,
                "subject": ss.subject.name,  # subject is an object
                "datetime": ss.datetime,
                "duration_minutes": ss.duration_minutes,
                "notes": ss.notes
            })

        return JsonResponse(ss_list, safe=False)

    return JsonResponse({"Error": "Method not allowed"})


def studySession(request,id):
    if request.method == "GET":
        session = StudySession.objects.get(id=id)
        session_dict = {
            "id": session.id,
            "subject": session.subject.name,
            "datetime": session.datetime,
            "duration_minutes":session.duration_minutes,
            "notes":session.notes
        }
        return JsonResponse(session_dict,safe=False)
    
    if request.method == "POST":
        try:
            data = json.loads(request.body)
        except:
            return json.JSONDecodeError({"Error":"Invalid json"},status=400)
        
        subject = data.get("subject")
        datetime = data.get("datetime",datetime.now())
        duration_minutes = data.get("duration_minutes",60)
        notes = data.get("notes","")
        session = StudySession.objects.create(subject=subject,datetime=datetime,
                                              duration_minutes=duration_minutes,notes=notes)
        return JsonResponse({"message":"Session created successfully"})

    if request.method == "PATCH":
        try:
            data = json.loads(request.body)
        except:
            return json.JSONDecodeError({"Error":"Invalid json"},status=400)
        
        subject = data.get("subject",None)
        datetime = data.get("datetime",None)
        duration_minutes = data.get("duration_minutes",None)
        notes = data.get("notes",None)
        session = StudySession.objects.get(id=id)
        if subject:
            session.subject = subject
        if datetime:
            session.datetime =datetime
        if duration_minutes:
            session.duration_minutes = duration_minutes
        if notes:
            session.notes = notes

        session.save()
        return JsonResponse({"message":"Updated succesfully"})

    if request.method == "DELETE":
        session = StudySession.objects.get(id=id)
        if session:
            session.delete()
            return JsonResponse({"message":"Deleted succesfully"})
        return JsonResponse({"error":"Can't delete session"})
    return JsonResponse({"error:Method not allowed"})

def frontend(request):
    """Serve the frontend HTML page"""
    return render(request, 'core/frontend.html')

def total_time(request,id):
    if request.method == "GET":
        try:
            subject = Subject.objects.get(id=id)
        except Subject.DoesNotExist:
            return JsonResponse({"error":"Study session does not exist"},status=404)
        
        ss_qs = StudySession.objects.filter(subject=subject)
        sum_total_time = 0
        for ss in ss_qs:
            sum_total_time += ss.duration_minutes
        return JsonResponse({"Total time":sum_total_time})

def search_by_date(request,date_string):
    """if request.method == "GET":
        
    #supozojme qe date_string eshte yyyy-mm-dd
        if int(date_string[:4]) > 2100:
            return JsonResponse({"Error":"Invalid year"})
        datetime_search = datetime.fromisoformat(date_string)
        try:
            ss_sq = StudySession.objects.filter(datetime__year=datetime_search.year,
                                                datetime__month=datetime_search.month,
                                                datetime__day=datetime_search.day)
        except StudySession.DoesNotExist:
            return JsonResponse({"Error":"Session not found"})

        ss_list=[]
        for ss in ss_sq:
            ss_list.append({
                "id":ss.id,
                "subject":ss.subject.name,
                "subject_id":ss.subject.id,
                "datetime":ss.datetime.isoformat() if ss.datetime else None,
                "duration_minutes":ss.duration_minutes,
                "notes":ss.notes
            })
        return JsonResponse(ss_list,safe=False)"""

    if request.method == "GET":
        
    #supozojme qe date_string eshte yyyy-mm-dd
        if int(date_string[:4]) > 2100:
            return JsonResponse({"Error":"Invalid year"})
        datetime_search = datetime.fromisoformat(date_string)
        
        ss_sq = StudySession.objects.filter(datetime__year=datetime_search.year,
                                                datetime__month=datetime_search.month,
                                                datetime__day=datetime_search.day)        
        ss_list=[]
        for ss in ss_sq:
            ss_list.append({
                "id":ss.id,
                "subject":ss.subject.name,
                "subject_id":ss.subject.id,
                "datetime":ss.datetime.isoformat() if ss.datetime else None,
                "duration_minutes":ss.duration_minutes,
                "notes":ss.notes
            })
        if ss_list == []:
            return JsonResponse({"Error":"Session not found"})
        return JsonResponse(ss_list,safe=False)
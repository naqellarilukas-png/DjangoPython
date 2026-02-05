#from django.test import TestCase
from rest_framework.test import APITestCase
from core.models import Subject,StudySession
from django.urls import reverse
from unittest.mock import patch, Mock
from rest_framework import status

# Create your tests here.
class SubjectTests(APITestCase):
    def setUp(self):
        self.subject1 = Subject.objects.create(
            name = "Test Name",
            description = "Test description"
        )
        self.subject2 = Subject.objects.create(
            name = "Test 2",
            description = "Test2"
        )

    def test_all_subjects(self):
        url = reverse("all-subjects")
        response = self.client.get(url)
        #print("Response: ",response)teston response
        #breakpoint()
        self.assertEqual(response.data[0]["id"],self.subject1.id)#keenID e ka vleren 1
        self.assertEqual(response.data[0]["description"],self.subject1.description)

    def test_all_subjects_post(self):
        payload = {"name":"Success","description":"Success"}
        url = reverse("all-subjects")
        response = self.client.post(url,payload)
        
        new_subject = Subject.objects.get(name="Success")
        #breakpoint()
        self.assertIsNotNone(new_subject)
        self.assertEqual(new_subject.description,payload["description"])

    def test_subject_get(self):
        url = reverse("single-subject",kwargs={"id":self.subject1.id})
        response = self.client.get(url)
        self.assertEqual(response.data["id"],self.subject1.id)
        self.assertEqual(response.data["description"],self.subject1.description)

    def test_subject_post(self):
        payload = {"name":"Test1","description":"Test test test test"}
        url = reverse("single-subject",kwargs={"id":self.subject1.id})
        response = self.client.post(url)
        new_subject = Subject.objects.get(name="Test1")
        self.assertIsNotNone(new_subject)
        self.assertEqual(new_subject.description,payload["description"])

    """def test_total_time_async(self):
        StudySession.objects.create(
            subject = self.subject1,
            datetime="2026-01-29",
            duration_minutes = 60,
            notes="Test testing"
        )
        url = reverse("total-time-all-subjects-async")
        response = self.client.get(url)
        breakpoint()
        self.assertEqual(response.data["id"],self.study_session1.id)"""
        
    def test_third_party(self):
        payload = {"name":"matt"}
        url = reverse("third-party-api")
        response = self.client.post(url,payload)
        self.assertEqual(response.data["name"],"matt")

    @patch("drf.views.requests.get")
    def test_third_party_api_mocked_response(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "count":1,
            "name":"matt",
            "age":54
        }
        mock_response.status_code = 200
        #breakpoint()
        mock_get.return_value = mock_response
        url = reverse("third-party-api")
        payload = {"name":"matt"}
        response = self.client.post(url,payload,format="json")
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        #self.assertEqual(Subject.objects.count(),1)

        #subject = Subject.objects.first()
        #self.assertEqual(subject.name,"matt")



#bej teste per study sessions te drf

class StudySessionTests(APITestCase):
    def setUp(self):
        self.subject = Subject.objects.create(name="Test1",description="Testtest")
        self.study_session1 = StudySession.objects.create(
            subject = self.subject,
            datetime = "2026-01-14",
            duration_minutes = 60,
            notes = "Test tes test"
        )
        self.study_session2 = StudySession.objects.create(
            subject = Subject.objects.filter(name="TIK"),
            datetime = "2026-01-20",
            duration_minutes = 90,
            notes = "Test test test teste test test test"
        )
    
    def test_all_sessions(self):
        url = reverse("all-study-sessions")
        response = self.client.get(url)
        #breakpoint()
        self.assertEqual(response.data[0]["id"],self.study_session1.id)
        self.assertEqual(response.data[0]["datetime"],self.study_session1.datetime)
        self.assertEqual(response.data[0]["duration_minutes"],self.study_session1.duration_minutes)
        self.assertEqual(response.data[0]["notes"],self.study_session1.notes)

    def test_all_sessions_post(self):
        payload = {"subject":self.subject,
                   "datetime":"2026-01-14T00:00:00Z","duration_minutes":60,"notes":"teste teste etst e"}
        url = reverse("all-study-sessions")
        response = self.client.post(url,payload)
        #print("Response: ",response)
        #breakpoint()
        ss_id = self.study_session1.id
        new_study_session = StudySession.objects.get(id=ss_id)
        self.assertIsNotNone(new_study_session)
        self.assertEqual(new_study_session.duration_minutes,payload["duration_minutes"])

    def test_get_session(self):
        ss_id = self.study_session1.id
        url = reverse("study-session",kwargs={"id":ss_id})
        response = self.client.get(url)
        #breakpoint()
        self.assertEqual(response.data["id"],self.study_session1.id)
        self.assertEqual(response.data["datetime"],self.study_session1.datetime)
        self.assertEqual(response.data["duration_minutes"],self.study_session1.duration_minutes)
        self.assertEqual(response.data["notes"],self.study_session1.notes)
    
    def test_post_session(self):
        payload = {"subject":self.subject,
        "datetime":"2026-01-14T00:00:00Z","duration_minutes":60,"notes":"teste teste etst e"}
        ss_id = self.study_session1.id
        url = reverse("study-session",kwargs={"id":ss_id})
        response = self.client.post(url,payload)
        new_study_session = StudySession.objects.get(id=ss_id)
        self.assertEqual(new_study_session.duration_minutes,payload["duration_minutes"])

    def test_total_time(self):
        subject_id=900
        url=reverse("study-session-total-time",kwargs={"id":subject_id})
        response=self.client.get(url)
        self.assertEqual(response.data,{"Error":"Subject not found"})

    def test_search_session_by_date(self):
        ss_id = self.study_session1.id
        url = reverse("search-session-by-date",kwargs={"id":ss_id})
        response=self.client.get(url)
        self.assertEqual(response.data,{"Error":"Session not found"})

    def test_total_time_all_subjects(self):
        url = reverse("total-time-all-subjects")
        response = self.client.get(url)
        #breakpoint()
        self.assertEqual(response.data[0]["Total Time"],self.study_session1.duration_minutes)

    def test_total_time_async(self):
        url = reverse("total-time-all-subjects-async")
        response = self.client.get(url)
        #breakpoint()
        self.assertEqual(response.data["id"],self.study_session1.id)  

    def test_total_sessions_per_day(self):
        url = reverse("total-sessions-per-day")
        response = self.client.get(url)
        breakpoint
        #self.assertEqual(response.data)
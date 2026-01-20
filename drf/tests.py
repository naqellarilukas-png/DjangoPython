from django.test import TestCase
from rest_framework.test import APITestCase
from core.models import Subject,StudySession
from django.urls import reverse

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
        """ self.study_session2 = StudySession.objects.create(
            subject = Subject.objects.filter(name="TIK"),
            datetime = "2026-01-20",
            duration_minutes = 90,
            notes = "Test test test teste test test test"
        )"""
    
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

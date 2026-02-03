from django.test import TestCase,Client
from core.models import Subject,StudySession
import json
# Create your tests here.
class SubjectTests(TestCase):
    def setUp(self):
        self.subject1 = Subject.objects.create(
            name = "Test Name",
            description = "Test description"
        )
        self.subject2 = Subject.objects.create(
            name = "Test 2",
            description = "Test2"
        )

    def test_get_subject(self):
        c = Client()
        subject_id=self.subject1.id
        response = c.get(f"/subject/{subject_id}/")
        #breakpoint()
        self.assertEqual(response.json()["name"],"Test Name")

    def test_patch_subject(self):
        c = Client()
        subject_id=self.subject1.id
        response = c.patch(f"/subject/{subject_id}/",json.dumps({"name":"New name","description":"New descr"}))
        #breakpoint()
        self.assertEqual(response.json()["message"],"Object Updated Succesfully")
        updated_subject = Subject.objects.get(id=subject_id)
        self.assertEqual(updated_subject.name,"New name")

    def test_delete_subject(self):
        c = Client()
        old_subject=self.subject1
        response = c.delete(f"/subject/{old_subject.id}/")
        #breakpoint()
        self.assertEqual(response.json(),{"message":"Deleted successfully"})

    
class StudySessionTests(TestCase):
    def setUp(self):
        self.subject1 = Subject.objects.create(
            name = "Test Name",
            description = "Test description"
        )
        self.st_session1 = StudySession.objects.create(
            subject = self.subject1,
            datetime = "2025-12-12",
            duration_minutes=60,
            notes="Test description"
        )
    def test_search_date_invalid_year(self):
        c = Client()
        response = c.get(f"/search-by-date/3000-12-12/")
        #breakpoint()
        self.assertEqual(response.json(),{"Error":"Invalid year"})

    def test_study_session_not_found(self):
        c = Client()
        response = c.get(f"/search-by-date/2025-12-17/")
        self.assertEqual(response.json(),{"Error":"Session not found"})

    def test_total_time_subject_not_found(self):
        c = Client()
        subject_id = 999
        response = c.get(f"/Total-time/{subject_id}/")
        self.assertEqual(response.json(),{"error":"Study session does not exist"})

    def test_get_session(self):
        c = Client()
        ss_id = self.st_session1.id
        response = c.get(f"/study-session/{ss_id}/")
        #breakpoint()
        self.assertEqual(response.json()["subject"],self.subject1.name)
        #self.assertJSONEqual(
        #    response.content,
        #    {"message":"Tested Successfully"}
        #)

    def test_post_session(self):
        c = Client()
        ss_id = self.st_session1.id
        response = c.post("/study-session/{ss_id}/",data=json.dumps({
            "subject": self.subject1.id,
            "datetime": "2026-01-22",
            "duration_minutes":70,
            "notes": "vklerhigjn"
        }),content_type="application/json")
        new_ss = StudySession.objects.get(id=ss_id)
        self.assertIsNotNone(new_ss)
        self.assertEqual(response.json(),{"message":"Session created successfully"})

    def test_patch_session(self):
        c = Client()
        ss_id = self.st_session1.id
        response = c.patch(f"/study-session/{ss_id}/",json.dumps({
            "subject":self.subject1,
            "datetime": "2025-12-12",
            "duration_minutes": 60,
            "notes": "Test description"
        }))
        self.assertEqual(response.json()["message"],"Updated succesfully")
        updated_session = StudySession.objects.get(id=ss_id)
        self.assertEqual(updated_session.subject,self.subject1)

    def test_delete_session(self):
        c = Client()
        old_session = self.st_session1
        response = c.delete(f"/study-session/{old_session.id}/")
        self.assertEqual(response.json(),{"message":"Deleted succesfully"})

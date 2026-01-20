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

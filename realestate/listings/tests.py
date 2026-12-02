from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from listings.models import Property, PropertyImage
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.core.files.uploadedfile import SimpleUploadedFile

# Create your tests here.
class PropertyAPITests(APITestCase):
    def test_anyone_can_view_properties(self):
        response = self.client.get('/listing/listings/')

        self.assertEqual(response.status_code, 200)

    def test_authenticated_agent_can_create_property(self):
        user = User.objects.create_user(
            username='agent1',
            password='testpassword123'
        )

        self.client.force_authenticate(user=user)

        data = {
            'title' : 'Test Apartment',
            'description' : 'A beuatiful apartment',
            'property_type' : 'Apartment',
            'price_per_year': '50000.00',
            'bedroom_count': 2,
            'bathroom_count': 2,
            'area_sqft': 1200,
            'furnishing_status': 'Furnished',
            'location': 'Dubai Marina',
        }

        response = self.client.post('/listing/listings/', data)

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Property.objects.count(), 1)
        self.assertEqual(Property.objects.first().agent, user)


    def test_unauthenticated_user_cannot_create_property(self):
        data = {
            'title' : 'Test Apartment',
            'description' : 'A beuatiful apartment',
            'property_type' : 'Apartment',
            'price_per_year': '50000.00',
            'bedroom_count': 2,
            'bathroom_count': 2,
            'area_sqft': 1200,
            'furnishing_status': 'Furnished',
            'location': 'Dubai Marina',
        }

        response = self.client.post('/listing/listings/', data)

        self.assertEqual(response.status_code, 403)


    def test_agent_cannot_update_another_agents_property(self):
        agent1 = User.objects.create_user(
            username='agent1',
            password='testpassword123'
        )
        agent2 = User.objects.create_user(
            username='agent2',
            password='testpassword123'
        )

        property = Property.objects.create(
            title='Test Apartment',
            description='A beautiful apartment',
            property_type='Apartment',
            price_per_year='50000.00',
            bedroom_count=2,
            bathroom_count=2,
            area_sqft=1200,
            furnishing_status='Furnished',
            location='Dubai Marina',
            agent=agent2
        )

        self.client.force_authenticate(user=agent1)

        response = self.client.get(f'/listing/listings/{id}')



    def test_property_list_query_count(self):
        agent = User.objects.create_user(
            username='agent',
            password='testpassword123'
        )

        for i in range(5):
            property = Property.objects.create(
            title=f'Apartment {i}',
            description='Beautiful apartment',
            property_type='Apartment',
            price_per_year='50000.00',
            bedroom_count=2,
            bathroom_count=2,
            area_sqft=1200,
            furnishing_status='Furnished',
            location='Dubai Marina',
            agent=agent
        )

            image= SimpleUploadedFile(
                name=f'image{i}.jpg',
                content=(
                    b'\xff\xd8\xff\xe0\x00\x10JFIF\x00'
                    b'\xff\xd9'
                ),
                content_type='image/jpeg'
            )

            PropertyImage.objects.create(
                property=property,
                image=image,
            )
    

        with CaptureQueriesContext(connection) as queries:
            response=self.client.get('/listing/listings/')

        self.assertEqual(response.status_code, 200)

        print(f'\nTotal database queries: {len(queries)}')
        for query in queries:
            print(query['sql'])
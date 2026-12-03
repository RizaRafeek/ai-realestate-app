from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from listings.models import Property, PropertyImage
from django.db import connection
from django.test.utils import CaptureQueriesContext
from django.core.files.uploadedfile import SimpleUploadedFile
from PIL import Image
from io import BytesIO
import os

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

        response = self.client.patch(f'/listing/listings/{property.pk}/', {'title': 'Modified Apartment'})
        self.assertEqual(response.status_code, 403)

        updated_property = Property.objects.get(pk=property.pk)
        self.assertEqual(updated_property.title, 'Test Apartment')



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


    def test_anyone_can_view_single_property(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        response = self.client.get(f'/listing/listings/{property.pk}/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Test Apartment')


    def test_authenticated_agent_can_update_own_property(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        self.client.force_authenticate(user=agent)

        response = self.client.patch(f'/listing/listings/{property.pk}/', {'title': 'Updated Apartment'})

        self.assertEqual(response.status_code, 200)

        updated_property = Property.objects.get(pk=property.pk)
        self.assertEqual(updated_property.title, 'Updated Apartment')


    def test_authenticated_agent_can_delete_own_property(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        self.client.force_authenticate(user=agent)

        response = self.client.delete(f'/listing/listings/{property.pk}/')

        self.assertEqual(response.status_code, 204)
        self.assertFalse(Property.objects.filter(pk=property.pk).exists())


    def test_agent_cannot_delete_another_agents_property(self):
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

        response = self.client.delete(f'/listing/listings/{property.pk}/')

        self.assertEqual(response.status_code, 403)
        self.assertTrue(Property.objects.filter(pk=property.pk).exists())


    def test_property_creation_rejects_negative_price(self):
        agent = User.objects.create_user(
            username='agent',
            password='testpassword123'
        )

        data = {
            'title' : 'Test Apartment',
            'description' : 'A beuatiful apartment',
            'property_type' : 'Apartment',
            'price_per_year': '-50000.00',  # Negative price
            'bedroom_count': 2,
            'bathroom_count': 2,
            'area_sqft': 1200,
            'furnishing_status': 'Furnished',
            'location': 'Dubai Marina',
        }

        self.client.force_authenticate(user=agent)

        response = self.client.post('/listing/listings/', data)

        self.assertEqual(response.status_code, 400)
        self.assertIn('price_per_year', response.data)
        self.assertEqual(Property.objects.count(), 0)


    def test_property_creation_rejects_missing_title(self):
        agent = User.objects.create_user(
            username='agent',
            password='testpassword123'
        )

        data = {
            'description' : 'A beuatiful apartment',
            'property_type' : 'Apartment',
            'price_per_year': '50000.00',
            'bedroom_count': 2,
            'bathroom_count': 2,
            'area_sqft': 1200,
            'furnishing_status': 'Furnished',
            'location': 'Dubai Marina',
        }

        self.client.force_authenticate(user=agent)

        response = self.client.post('/listing/listings/', data)

        self.assertEqual(response.status_code, 400)
        self.assertIn('title', response.data)
        self.assertEqual(Property.objects.count(), 0)


    def test_filter_properties_by_property_type(self):
        agent = User.objects.create_user(
            username='agent',
            password='testpassword123'
        )

        Property.objects.create(
            title='Apartment 1',
            description='A beautiful apartment',
            property_type='Apartment',
            price_per_year='50000.00',
            bedroom_count=2,
            bathroom_count=2,
            area_sqft=1200,
            furnishing_status='Furnished',
            location='Dubai Marina',
            agent=agent
        )

        Property.objects.create(
            title='Villa 1',
            description='A luxurious villa',
            property_type='Villa',
            price_per_year='150000.00',
            bedroom_count=4,
            bathroom_count=3,
            area_sqft=3000,
            furnishing_status='Unfurnished',
            location='Palm Jumeirah',
            agent=agent
        )

        response = self.client.get('/listing/listings/?property_type=Apartment')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['property_type'], 'Apartment')




    def test_property_list_pagination(self):
        agent = User.objects.create_user(
            username='agent',
            password='testpassword123'
        )

        for i in range(3):
            Property.objects.create(
                title=f'Apartment {i}',
                description='A beautiful apartment',
                property_type='Apartment',
                price_per_year='50000.00',
                bedroom_count=2,
                bathroom_count=2,
                area_sqft=1200,
                furnishing_status='Furnished',
                location='Dubai Marina',
                agent=agent
            )

        response = self.client.get('/listing/listings/?page=1')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 2)  # Assuming default page size is 2

        self.assertEqual(response.data['count'], 3)
        self.assertIsNotNone(response.data['next'])

        response = self.client.get('/listing/listings/?page=2')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 1)  # Remaining properties on page 2



    def test_owner_can_upload_property_image(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        self.client.force_authenticate(user=agent)
        image_buffer = BytesIO()
        Image.new('RGB', (100, 100), color='red').save(image_buffer, format='JPEG')

        image = SimpleUploadedFile(
            name='test_image.jpg',
            content=image_buffer.getvalue(),
            content_type='image/jpeg'
        )

        response = self.client.post(f'/listing/images/', {'property': property.pk, 'image': image})

        self.assertEqual(response.status_code, 201)
        self.assertEqual(PropertyImage.objects.count(), 1)
        self.assertEqual(PropertyImage.objects.first().property, property)



    def test_property_image_rejects_file_over_5mb(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        self.client.force_authenticate(user=agent)

        image_buffer = BytesIO()

        random_pixels = os.urandom(3000 * 3000 * 3)

        Image.frombytes('RGB', (3000, 3000), random_pixels).save(
            image_buffer,
            format='JPEG',
            quality=100
        )

        image_content = image_buffer.getvalue()

        print(f"Image size: {len(image_content) / (1024 * 1024):.2f} MB")

        self.assertGreater(len(image_content), 5 * 1024 * 1024)

        image = SimpleUploadedFile(
            name='large_image.jpg',
            content=image_content,
            content_type='image/jpeg'
        )
        
        response = self.client.post(f'/listing/images/', {'property': property.pk, 'image': image})

        self.assertEqual(response.status_code, 400)
        self.assertIn('image', response.data)


    def test_property_image_rejects_unsupported_file_type(self):
        agent = User.objects.create_user(
            username='agent',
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
            agent=agent
        )

        self.client.force_authenticate(user=agent)

        invalid_file = SimpleUploadedFile(
            name='document.txt',
            content=b'This is not an image',
            content_type='text/plain'
        )

        response = self.client.post(
            '/listing/images/',
            {'property': property.pk, 'image': invalid_file}
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('image', response.data)
        self.assertEqual(PropertyImage.objects.count(), 0)


    def test_agent_cannot_upload_image_to_another_agents_property(self):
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

        image_buffer = BytesIO()
        Image.new('RGB', (100, 100), color='red').save(
            image_buffer,
            format='JPEG'
        )

        image = SimpleUploadedFile(
            name='test_image.jpg',
            content=image_buffer.getvalue(),
            content_type='image/jpeg'
        )

        response = self.client.post(
            '/listing/images/',
            {'property': property.pk, 'image': image}
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(PropertyImage.objects.count(), 0)

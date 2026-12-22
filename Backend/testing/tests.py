from django.test import TestCase, SimpleTestCase
from testing.views import *
from relationship.models import OldCustomer
from rest_framework.test import APIRequestFactory, APITestCase
from rest_framework import status
from django.urls import reverse
from testing.serializers import CustomerSerialzier
from django.contrib.auth.models import User

# Create your tests here.
class CalculationTests(SimpleTestCase):
    def test_calculate_total(self):
        result = calculate_total(100, 3)
        self.assertEqual(result, 300)

# check model for create record
class CustomerModelTests(TestCase):
    def test_create_customer(self):
        customer = OldCustomer.objects.create(name="Shiva", username="Shiva", email="shiv@example.com")
        self.assertEqual(customer.name, "Shiva")
        self.assertEqual(customer.email, "shiv@example.com")

# testCses with class method 
class CustomerModelTestsWithClsMethod(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.customer = OldCustomer.objects.create(name="Shiv", username="Shiva", email="shiv@example.com")

    def test_customer_name(self):
        self.assertEqual(self.customer.name, "Shiv")

    def test_customer_username(self):
        self.assertEqual(self.customer.username, "Shiva")

    def test_customer_email(self):
        self.assertEqual(self.customer.email, "shiv@example.com")

    def test_customer_count(self):
        self.assertEqual(OldCustomer.objects.count(),1)

# test using APIRequestFactory
#funtion based view test
factory = APIRequestFactory()
request = factory.get("/api/customers/")
response = customer_list(request)
print(response.status_code)
print(response.data)

#class based view test
request = factory.get("/api/customers/")
view = CustomerView.as_view()
response = view(request)
print(response.status_code)
print(response.data)

# test rest api
class customerApiTest(APITestCase):
    def setUp(self):
        OldCustomer.objects.create(name="Shiv", email="shiv@example.com", username="Shiv")
        OldCustomer.objects.create(name="Parvati", email="parvati@example.com", username="Parvati")
        OldCustomer.objects.create(name="Vishu", email="vishu@example.com", username="Vishu")

    # get all record
    def test_get_all_customers(self):
        response = self.client.get("/testapi/customers")
        print('response', response)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        print(response.data)
        self.assertEqual(len(response.data['results']), 3)

    # get single record
    def test_get_single_customer(self):
        customer = OldCustomer.objects.get(email="shiv@example.com")
        response = self.client.get(f"/testapi/updatecustomer/{customer.id}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Shiv" )
        self.assertEqual(response.data["email"],"shiv@example.com")

    # post check
    def test_create_customer(self):
        data = {"name": "Krishna", "email": "krishna@example.com", "age": "Krishna"}
        response = self.client.post("/testapi/customers", data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["name"], "Krishna")
        self.assertTrue(OldCustomer.objects.filter(email="krishna@example.com").exists()
    )

# customer update
class CustomerUpdateDeleteTests(APITestCase):
    def setUp(self):
        self.customer = OldCustomer.objects.create(name="Shiv", email="shiv@example.com", username="Shiv")
        self.url = reverse("updatecustomer", kwargs={"pk": self.customer.pk})

    def test_update_customer_put(self):
        data = {"name": "Parvati", "email": "parvati@example.com", "username": "Parvati"}
        response = self.client.put(self.url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["name"], "Parvati")
        self.customer.refresh_from_db()
        self.assertEqual(self.customer.name, "Parvati")
        self.assertEqual(self.customer.email, "parvati@example.com")
        self.assertEqual(self.customer.username,"Parvati")

# customer delete
def test_delete_customer(self):
    response = self.client.delete(self.url)
    self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
    self.assertFalse(OldCustomer.objects.filter(pk=self.customer.pk).exists())

class CustomerSerializerTest(TestCase):
    def test_valid_customer_data(self):
        data = {
            "name": "Shiv",
            "email": "shiv@example.com",
            "age": 25
        }
        serializer = CustomerSerialzier(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.errors, {})
        self.assertEqual(serializer.validated_data["name"],"Shiv")
        self.assertEqual(serializer.validated_data["email"], "shiv@example.com")
        self.assertEqual(serializer.validated_data["username"], "Shiv")

class CustomerAuthenticationTest(APITestCase):
    def test_anonymous_user_can_view_customers(self):
        response = self.client.get('/api/customers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_anonymous_user_cannot_create_customer(self):
        data = {"name": "Shiv", "email": "shiv@example.com", "username": "Shiv"}
        response = self.client.post('/api/customers/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

class CustomerAuthenticationTest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="shiv", password="test12345")

    def test_authenticated_user_can_create_customer(self):
        self.client.force_authenticate(user=self.user)
        data = {"name": "Shiv", "email": "shiv@example.com", "username": "Shiv"}
        response = self.client.post('/api/customers/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(OldCustomer.objects.count(), 1)

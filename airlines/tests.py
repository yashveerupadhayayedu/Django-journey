from django.test import TestCase
from .models import Airport, Flight

class FlightTestCase(TestCase):

    def setUp(self):
        # creating airports 

        a1 = Airport.objects.create(code="AAA", city="city A")
        a2 = Airport.objects.create(code="BBB", city="city B")

        # create flights
        Flight.objects.create(origin=a1, destination=a2, duration=200)
        Flight.objects.create(origin=a1, destination=a1, duration=100)
        Flight.objects.create(origin=a1, destination=a2, duration=100)

    def test_deperature_count(self):
        a = Airport.objects.get(code="AAA")
        self.assertEqual(a.departures.count(), 3)

    def test_arrival_count(self):
        a = Airport.objects.get(code="AAA")
        self.assertEqual(a.arrivals.count(), 1)

    def test_valid_flight(self):
        a = Airport.objects.get(code="AAA")
        b = Airport.objects.get(code="BBB")
        f = Flight.objects.get(origin=a, destination=b, duration=100)
        self.assertTrue(f.is_valid_flight())



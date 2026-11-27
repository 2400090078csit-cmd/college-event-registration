import unittest

from event_registration import Event


class TestEventRegistration(unittest.TestCase):
    def test_registration_respects_seat_limit(self):
        event = Event("Tech Fest", 1)

        self.assertTrue(event.register("Anu"))
        self.assertFalse(event.register("Bala"))
        self.assertEqual(len(event.registrations), 1)


if __name__ == "__main__":
    unittest.main()

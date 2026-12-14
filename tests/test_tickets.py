import unittest
from tickets import close

class Tickets(unittest.TestCase):
    def test_close(self):
        self.assertTrue(close({'closed': False})['closed'])
    def test_idempotence(self):
        ticket = {'closed': False}
        close(ticket)
        close(ticket)
        self.assertTrue(ticket['closed'])

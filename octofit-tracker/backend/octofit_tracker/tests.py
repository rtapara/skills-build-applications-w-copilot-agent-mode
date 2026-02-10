from django.test import TestCase
from .models import User, Team, Activity, Leaderboard, Workout

class ModelTests(TestCase):
    def setUp(self):
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')
        tony = User.objects.create(name='Tony Stark', email='tony@marvel.com', team=marvel)
        Activity.objects.create(user=tony, type='Running', duration=30)
        Leaderboard.objects.create(user=tony, points=100)
        Workout.objects.create(name='Full Body', description='Entrenamiento completo', duration=60)

    def test_user(self):
        self.assertEqual(User.objects.count(), 1)
    def test_team(self):
        self.assertEqual(Team.objects.count(), 2)
    def test_activity(self):
        self.assertEqual(Activity.objects.count(), 1)
    def test_leaderboard(self):
        self.assertEqual(Leaderboard.objects.count(), 1)
    def test_workout(self):
        self.assertEqual(Workout.objects.count(), 1)

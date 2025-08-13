from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    team = models.CharField(max_length=100)
    number = models.IntegerField()
    nation = models.CharField(max_length=50)
    position = models.CharField(max_length=20)
    age = models.CharField(max_length=10)

    minutes = models.IntegerField()
    goals = models.IntegerField()
    assists = models.IntegerField()
    penalty_shoot_on_goal = models.IntegerField()
    penalty_shoot = models.IntegerField()
    total_shoot = models.IntegerField()
    shoot_on_target = models.IntegerField()
    yellow_cards = models.IntegerField()
    red_cards = models.IntegerField()
    touches = models.IntegerField()
    dribbles = models.IntegerField()
    tackles = models.IntegerField()
    blocks = models.IntegerField()

    xg = models.FloatField()
    npxg = models.FloatField()
    xag = models.FloatField()
    shot_creating_actions = models.IntegerField()
    goal_creating_actions = models.IntegerField()
    passes_completed = models.IntegerField()
    passes_attempted = models.IntegerField()
    pass_completion_pct = models.FloatField(null=True, blank=True)
    progressive_passes = models.IntegerField()
    carries = models.IntegerField()
    progressive_carries = models.IntegerField()
    dribble_attempts = models.IntegerField()
    successful_dribbles = models.IntegerField()

    date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.team})"

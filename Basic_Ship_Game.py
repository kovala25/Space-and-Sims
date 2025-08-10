import random
import scipy
from scipy.stats import binomtest

# Setting up some simple classes to run simulations between different types of ships and...
# ... different costs of sets of ships to see which has an advantage

# LATER: add faction bonuses to ships.



# Ships will have a number of hitpoints, a number of dice to attack with, and an armor value that the...
# ... attacking ship must cross in order to land a hit.

class Ship:

    def __init__(self, armor, num_attacks, hitpoints):
        self.armor = armor
        self.num_attacks = num_attacks
        self.hitpoints = hitpoints

    # How many attacks pierced the armor?
    def take_damage(self, dice_values):
        # For each dice roll:
        for attack in range(len(dice_values)):
            if dice_values[attack] > self.armor:
                self.hitpoints -= 1
    # Generate random dice rolls. Number of dice rolls will be dependent on what subclass of...
    # ... ship is being used (and later what faction/bonuses are involved).
    def roll_dice(self):
        dice_values = []
        for dice in range(self.num_attacks):
            temp_dice_roll = random.randint(1,6)
            dice_values.append(temp_dice_roll)
        return dice_values

# Each subtype of ship will have a cost attached to it. 

class Destroyer(Ship):

    # Here we add the cost of our sub-class
    cost = 2

    def __init__(self):
        # Use super to call ship's init, but then specify the destroyer's instance of...
        # ... armor, attacks, and hit points.
        super().__init__(armor=2, num_attacks=1, hitpoints=1)
    

class Cruiser(Ship):
    # Here we add the cost of our sub-class
    cost = 5



    def __init__(self):
        # Use super to call ship's init, but then specify the destroyer's instance of...
        # ... armor, attacks, and hit points.
        super().__init__(armor=3, num_attacks=1, hitpoints=2)




test = Cruiser()

print(test.armor)

# Test 1: does 1 destroyer beat 1 cruiser? Simulate many times and record fraction...
# ... if times where the destroyer wins. Use this (and number of sims) to run a simple t-test...
# ... I will also let the destroyer go first (later tests can vary this!).

sims = 1000

num_destroyer_wins = 0

for sim in range(sims):
    first_destroyer = Destroyer()
    #second_destroyer = Destroyer()

    first_cruiser = Cruiser()

    # Each round continues until one side is sunk
    while((first_destroyer.hitpoints > 0) and
          first_cruiser.hitpoints > 0 ):
        # Destroyer attacks:
        destroyer_roll1 = first_destroyer.roll_dice()
        #destroyer_roll2 = second_destroyer.roll_dice()
        # Just use "+" and no "[]" to concatenate!
        # all_destroyer_dice = destroyer_roll1 + destroyer_roll2
        all_destroyer_dice = destroyer_roll1

        # Check for a hit to cruiser:
        first_cruiser.take_damage(all_destroyer_dice)

        # If the cruiser is still alive, the cruiser attacks.
        if(first_cruiser.hitpoints > 0):
            cruiser_roll1 = first_cruiser.roll_dice()
            all_cruiser_dice = cruiser_roll1
            # check for hits to destroyer:
            first_destroyer.take_damage(all_cruiser_dice)
    
    # Who won?
    if first_destroyer.hitpoints > 0:
        num_destroyer_wins += 1

# What fraction of sims did the destroyer win?
fraction_destroyer_won = num_destroyer_wins/sims


# Perform binomial test
result = binomtest(num_destroyer_wins, sims, p=0.5, alternative='two-sided')

# Print results
print(f"Destroyer wins: {num_destroyer_wins} out of {sims}")
print(f"p-value: {result.pvalue:.4f}")

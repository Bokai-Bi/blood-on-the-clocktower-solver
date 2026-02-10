# Solver for blood on the clocktower games
# Assumptions:
# - All players in is_lying_role() are lying, otherwise never lying
# - 
from enum import Enum
from functools import reduce

while True:
    print('''Supported scripts:
    1: Bad Moon Rising''')
    script = input("Which script are you playing on? (1-1): ")
    if script == "1":
        print("You are playing on Bad Moon Rising")
        from bad_moon_defs import *
        break
    else:
        print("Invalid input. Please enter a number between 1 and 1.")

while True:
    playercount = input("Enter the number of players: ")
    try:
        playercount = int(playercount)
        break
    except ValueError:
        print("Invalid input. Please enter a number.")

def get_base_role_count(playercount: int) -> (int, int, int, int):
    if playercount == 5:
        return (3,0,1,1)
    elif playercount == 6:
        return (3,1,1,1)
    elif playercount == 7:
        return (5,0,1,1)
    elif playercount == 8:
        return (5,1,1,1)
    elif playercount == 9:
        return (5,2,1,1)
    elif playercount == 10:
        return (7,0,2,1)
    elif playercount == 11:
        return (7,1,2,1)
    elif playercount == 12:
        return (7,2,2,1)
    elif playercount == 13:
        return (9,0,3,1)
    elif playercount == 14:
        return (9,1,3,1)
    elif playercount == 15:
        return (9,2,3,1)

class World:
    # A pure game-mechanical view of the world
    def __init__(self, roles: list[Role], known_events: list[list[Event]]):
        self.roles = roles
        self.events = known_events

    def role_count_possible(self) -> bool:
        base_role_count = get_base_role_count(len(self.roles))
        actual_town = reduce(lambda x, y: x + (1 if is_town_role(y) else 0), self.roles, 0)
        actual_outsiders = reduce(lambda x, y: x + (1 if is_outsider_role(y) else 0), self.roles, 0)
        actual_minions = reduce(lambda x, y: x + (1 if is_minion_role(y) else 0), self.roles, 0)
        actual_demons = reduce(lambda x, y: x + (1 if is_demon_role(y) else 0), self.roles, 0)
        if Role.GODFATHER in self.roles:
            return (
                actual_town == base_role_count[0] - 1 and
                actual_outsiders == base_role_count[1] + 1 and
                actual_minions == base_role_count[2] and
                actual_demons == base_role_count[3]
            ) or (
                actual_town == base_role_count[0] + 1 and
                actual_outsiders == base_role_count[1] - 1 and
                actual_minions == base_role_count[2] and
                actual_demons == base_role_count[3]
            )
        else:
            return (
                actual_town == base_role_count[0] and
                actual_outsiders == base_role_count[1] and
                actual_minions == base_role_count[2] and
                actual_demons == base_role_count[3]
            )
    def world_possible(self) -> bool:
        """Check if the world is possible. A possible world is one where every event is accounted for.
        Either:
        - Claimed by a bad person (lie, discard)
        - Claimed by a good person and did happen
        - Claimed by a good person but was obstructed"""
        # verify role count possible
        if not self.role_count_possible():
            return False
            
        # verify events are possible
        # discard events claimed by lying players
        for i in range(len(self.roles)):
            if is_lying_role(self.roles[i]):
                self.events = filter(lambda x: x.proposer != i, self.events)
        
        expected_night_deaths = 0 # all night deaths are general
        expected_general_poisonings = 0
        expected_general_protections = 0
        possible_drunk_pairs = [] # THIS IS BAD MOON SPECIFIC? List of list of players, one of whom is poisoned/drunked
        true_events = []

        def iterate(remaining_events: list[list[Event]], is_night: bool) -> list[list[Event]]:
            curr_events = remaining_events[0]
            if is_night:
                for event in curr_events:
                    
                true_death_count = reduce(lambda x, y: x + (1 if isinstance(y, NightDeathEvent) else 0), curr_events, 0)

                
            else:
                ...
            
            true_events.append(curr_events)

        return iterate(self.events, True, expected_night_deaths, expected_poisonings)
    

def simulate_game(claims: list[Role]) -> list[list[Role]]:
    """Given a list of claims, return lists of possible roles"""
    original_claims = claims.copy()

    # for each demon + minion player combination, simulate a world

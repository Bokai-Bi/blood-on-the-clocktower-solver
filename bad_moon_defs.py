from enum import Enum
class Player:
    int
    # specially, -1 are gameplay events that must be true
    # -2 are events filled by deduction

class Role(Enum):
    GRANDMOTHER = "grandmother"
    SAILOR = "sailor"
    CHAMBERMAID = "chambermaid"
    EXORCIST = "exorcist"
    INNKEEPER = "innkeeper"
    GAMBLER = "gambler"
    GOSSIP = "gossip"
    COURTIER = "courtier"
    PROFESSOR = "professor"
    MINSTREL = "minstrel"
    TEA_LADY = "tea_lady"
    PACIFIST = "pacifist"
    FOOL = "fool"
    GOON = "goon"
    LUNATIC = "lunatic"
    TINKER = "tinker"
    MOONCHILD = "moonchild"
    GODFATHER = "godfather"
    DEVILS_ADVOCATE = "devils_advocate"
    ASSASSIN = "assassin"
    MASTERMIND = "mastermind"
    ZOMBUUL = "zombuul"
    PUKKA = "pukka"
    SHABALOTH = "shabaloth"
    PO = "po"

class PlayerData:
    def __init__(self, role: Role, alive: bool = True, grandmother_target: Player = None):
        self.role = role
        self.alive = alive
        self.grandmother_target = grandmother_target


def is_town_role(role: Role) -> bool:
    return role in [Role.GRANDMOTHER, Role.SAILOR, Role.CHAMBERMAID, Role.EXORCIST, Role.INNKEEPER, Role.GAMBLER, Role.GOSSIP, Role.COURTIER, Role.PROFESSOR, Role.MINSTREL, Role.TEA_LADY, Role.PACIFIST, Role.FOOL]

def is_outsider_role(role: Role) -> bool:
    return role in [Role.GOON, Role.LUNATIC, Role.TINKER, Role.MOONCHILD]

def is_minion_role(role: Role) -> bool:
    return role in [Role.GODFATHER, Role.DEVILS_ADVOCATE, Role.ASSASSIN, Role.MASTERMIND]

def is_demon_role(role: Role) -> bool:
    return role in [Role.ZOMBUUL, Role.PUKKA, Role.SHABALOTH, Role.PO]

def is_lying_role(role: Role) -> bool:
    return is_demon_role(role) or is_minion_role(role) or role in [Role.GOON, Role.LUNATIC]

def is_good_role(role: Role) -> bool:
    return is_town_role(role) or is_outsider_role(role)

def is_bad_role(role: Role) -> bool:
    return is_demon_role(role) or is_minion_role(role)

def is_protected_by_tealady(player: Player, players: list[PlayerData]) -> bool:
    total_players = len(players)

    def left(player: Player) -> Player:
        return player - 1 if player > 0 else total_players - 1
    
    def right(player: Player) -> Player:
        return player + 1 if player < total_players - 1 else 0
    
    if left(player).role == Role.TEA_LADY:
        if is_good_role(players[player].role) and is_good_role(players[left(left(player))].role):
            return True
    elif right(player).role == Role.TEA_LADY:
        if is_good_role(players[player].role) and is_good_role(players[right(right(player))].role):
            return True
        
    return False


class Event:
    def __init__(self, proposer: Player):
        self.proposer = proposer
        self.obstructed_by = None # refers to an event, None means not obstructed

class NightDeathEvent(Event):
    def __init__(self, victim: Player):
        super().__init__(-1)
        self.victim = victim
        self.attributed_to = None # refers to an event

class TinkerDayDeathEvent(Event):
    def __init__(self, victim: Player):
        super().__init__(-1)
        self.victim = victim

class TinkerNightDeathEvent(Event):
    def __init__(self, victim: Player):
        super().__init__(-2)
        self.victim = victim

class VotedEvent(Event):
    def __init__(self, voted: Player):
        super().__init__(-1)
        self.voted = voted

class VoteProtectedEvent(Event):
    def __init__(self, protected: Player):
        super().__init__(-1)
        self.protected = protected
        self.attributed_to = None # refers to an event

class ResurrectedEvent(Event):
    def __init__(self, resurrected: Player):
        super().__init__(-1)
        self.resurrected = resurrected
        self.attributed_to = None # refers to an event

class SailorEvent(Event):
    def __init__(self, proposer: Player, protected: Player):
        super().__init__(proposer)
        self.protected = protected

class ExorcistEvent(Event):
    def __init__(self, proposer: Player, exorcised: Player):
        super().__init__(proposer)
        self.exorcised = exorcised

class InnkeeperEvent(Event):
    def __init__(self, proposer: Player, protected1: Player, protected2: Player, drunked: Player):
        super().__init__(proposer)
        self.protected1 = protected1
        self.protected2 = protected2
        self.drunked = drunked

class GamblerEvent(Event):
    def __init__(self, proposer: Player, gambled: Player, gambled_role: Role):
        super().__init__(proposer)
        self.gambled = gambled
        self.gambled_role = gambled_role

class GossipEvent(Event):
    def __init__(self, proposer: Player, gossiped: list[Player], gossiped_role: Role):
        super().__init__(proposer)
        self.gossiped = gossiped
        self.gossiped_role = gossiped_role

class NonStandardGossipEvent(Event):
    def __init__(self, proposer: Player):
        super().__init__(proposer)

class CourtierEvent(Event):
    def __init__(self, proposer: Player, selected_role: Role):
        super().__init__(proposer)
        self.selected_role = selected_role

class ProfessorEvent(Event):
    def __init__(self, proposer: Player, target: Player):
        super().__init__(proposer)
        self.target = target

class MinstrelEvent(Event):
    def __init__(self, proposer: Player, dead_minion: Player):
        super().__init__(proposer)

class TeaLadyEvent(Event):
    def __init__(self, proposer: Player, target: Player):
        super().__init__(proposer)
        self.target = target

class PacifistEvent(Event):
    def __init__(self, proposer: Player):
        super().__init__(proposer)

class FoolEvent(Event):
    def __init__(self):
        super().__init__(-2)

# don't want to think about these, assume always lie
class GoonEvent(Event):
    pass
class LunaticEvent(Event):
    pass

class MoonchildEvent(Event):
    def __init__(self, proposer: Player, target: Player):
        super().__init__(proposer)
        self.target = target

class GodfatherEvent(Event):
    def __init__(self, perpetrator: Player, dead_outsider: Player, victim: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.dead_outsider = dead_outsider
        self.victim = victim

class DevilsAdvocateEvent(Event):
    def __init__(self, perpetrator: Player, protected: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.protected = protected

class AssassinEvent(Event):
    def __init__(self, perpetrator: Player, victim: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.victim = victim

class MastermindEvent(Event):
    pass # if this happen we'd lose lmao

class PukkaPoisonEvent(Event):
    def __init__(self, perpetrator: Player, victim: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.victim = victim

class ShabalothKillEvent(Event):
    def __init__(self, perpetrator: Player, victim1: Player, victim2: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.victim1 = victim1
        self.victim2 = victim2

class ShabalothRegurgitateEvent(Event):
    def __init__(self, perpetrator: Player, revived: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.revived = revived

class PoChargeEvent(Event):
    def __init__(self, perpetrator: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator

class PoTripleKillEvent(Event):
    def __init__(self, perpetrator: Player, victim1: Player, victim2: Player, victim3: Player):
        super().__init__(-2)
        self.perpetrator = perpetrator
        self.victim1 = victim1
        self.victim2 = victim2
        self.victim3 = victim3
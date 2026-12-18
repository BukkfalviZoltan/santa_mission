from datetime import date

from gift import Gift
from reindeer import Reindeer


class Sleigh:
    OWNER = "Santa Claus"
    MINIMUM_REINDEER = 4
    MAXIMUM_REINDEER = 8
    
    def __init__(self, weight: float):
        if weight > 100:
            raise ValueError("Sleigh can only carry up to 100kg")
        self.reindeers: list[Reindeer] = []
        self.max_weight = weight
        self.gifts: list[Gift] = []
        self._is_flying = False
        
        
    def add_reindeer(self, reindeer: Reindeer) -> None:
        if self._is_flying:
            raise ValueError("You can't add reindeer when flying!")
        if len(self.reindeers) >= Sleigh.MAXIMUM_REINDEER:
            raise ValueError("You can't add anym more reindeers to this sleigh!")
        elif reindeer in self.reindeers:
            raise ValueError(f"{reindeer.name} already in sleigh")
        self.reindeers.append(reindeer)
    
    def remove_reindeer(self, reindeer: Reindeer) -> None:
            if self._is_flying:
                raise ValueError("You can't remove reindeer when flying!")
            elif reindeer not in self.reindeers:
                raise ValueError(f"{reindeer.name} not in sleigh")
            else:
                self.reindeers.remove(reindeer)
    
    def calculate_weight(self) -> float:
        # weight = 0
        # for gift in self.gifts:
        #     weight += gift.weight
        #     return weight
        return sum(gift.weight for gift in self.gifts)
    
    def load_gift(self, gift: Gift) -> None:
        if self._is_flying:
            raise ValueError("Can't load gifts during flying")
        if self.calculate_weight() + gift.weight > self.max_weight:
            raise ValueError(f"Weight exceeds {self.max_weight}!")
        self.gifts.append(gift)
    
    #@staticmethod   
    def _is_christmas(self, current_date: date) -> bool:
        #christmas = date(2026, 12, 24)
        return current_date.month == 12 and current_date.day == 24
    
    def _check_reindeer(self) -> bool:
        if len(self.reindeers) < Sleigh.MINIMUM_REINDEER:
                    return False
        for reindeer in self.reindeers:
            if reindeer.is_ready():
                continue
            else:
                return False
        return True
        
        
    def _check_gift(self) -> bool:
            if len(self.gifts) < 1:
                return False
            return not self.calculate_weight() > self.max_weight
        
    def set_flying(self, state: bool) -> None:
        self._is_flying = state
        
    def take_off(self) -> None:
        if not self._is_christmas(date.today()):
            raise ValueError("Sleigh will only take off on Christmas.")
        elif not self._check_reindeer():
            raise ValueError("Sleigh will only take off with enough reindeers.")
        elif not self._check_gift():
            raise ValueError("Sleigh will only take off with 100kg of gifts..")
        elif self._is_flying:
            raise ValueError("Sleigh already flying!")
        
        for reindeer in self.reindeers:
            reindeer.pull()
        self.set_flying(True)
        print("HO-HO-HO!")  
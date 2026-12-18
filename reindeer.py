class Reindeer:
    species: "Reindeer"
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self._energy = 100
        
    def get_energy(self) -> int:
        return self._energy
    
    def pull(self) -> None:
        
        can_pull = self._energy >= 20
        if can_pull:
            print("Reindeer starts pulling the sleigh!")
            self._energy -= 20
        else:
            raise ValueError("Reindeer doesn't have enough energy to pull!")

    def rest(self) -> None:
        boost = self._energy + 30
        if boost >= 100:
            print("You can't overdrive the reindeer!")
            self._energy = 100
        else:
            self._energy = boost
            
    def is_ready(self) -> bool:
       return self._energy >= 20             
    
    def __str__(self) -> str:
        return f"Name: {self.name}, age: {self.age}"

# rudolph = Reindeer("Rudolph",3)
# print(rudolph.get_energy())
# rudolph.pull()
# rudolph.pull()
# print(rudolph.get_energy())
# rudolph.rest()
# print(rudolph.get_energy())
# print(rudolph)
# print(rudolph.is_ready())
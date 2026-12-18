from dataclasses import dataclass


@dataclass
class Gift:
    
    name: str
    recipient: str
    weight: float
    destination: str
        
    def __post__init__(self) -> None:
        if not self.name.strip():
            raise ValueError("Name can not be empty!")
        if not self.recipient.strip():
            raise ValueError("Name can not be empty!")
        if self.weight <= 0:
            raise ValueError("Weight can't be negative or zero")
        if not self.destination.strip():
            raise ValueError("Destination must be stated!")
        
    def __str__(self) -> str:
        return f"{self.name} to {self.recipient}. Weight: {self.weight}. Adress: {self.destination}"


gift1 = Gift("Game", "Zsombor", 2, "Budapest")

print(gift1)

# def __init__(self, name: str, recipient: str, weight: float, destination: str):
#         if not name:
#             raise ValueError("Name can not be empty!")
#         if not recipient:
#             raise ValueError("Name can not be empty!")
#         if weight <= 0:
#             raise ValueError("Weight can't be negative or zero")
#         self.name = name
#         self.recipient = recipient
#         self.weight = weight
#         self.destination = destination
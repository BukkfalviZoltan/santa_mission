
from gift import Gift
from reindeer import Reindeer
from sleigh import Sleigh


def main() -> None:
    rudolf = Reindeer("Rudolf",4)
    dasher = Reindeer("Dasher",6)
    comet = Reindeer("Comet",7)
    prancer = Reindeer("Prancer",2)
    dasher = Reindeer("Dasher",3)
    
    gift1 = Gift("Game", "Zsombor",1.5,"Budapest")
    gift2 = Gift("Scooter", "Jenő",25, "Csepel")
    gift3 = Gift("Python book", "Zoli", 2, "Budapest")
    gift4 = Gift("Bicycle", "Enikő", 12, "Budapest")
    
    sleigh = Sleigh(100)
    
    for reindeer in [rudolf,dasher,comet,prancer,dasher]:
        try:
            sleigh.add_reindeer(reindeer)
        except ValueError as error:
            print(error)
    
    for gift in [gift1, gift2, gift3, gift4]:
        try:
            sleigh.load_gift(gift)
        except ValueError as error:
            print(error)
            
            
    sleigh.take_off()     

if __name__ == "__main__":
    main()

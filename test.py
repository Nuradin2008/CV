class Kort:
  def __init__(self, farg: str, varde: int):
    self.farg = farg
    self.varde = varde
  
  
hand = [Kort("hjärter", 5), Kort("spader", 12)]
k = Kort("spader", 12)
print(k == hand[1])
print(k is hand[1])
print(k in hand)
print(Kort("ruter", 5) in hand)
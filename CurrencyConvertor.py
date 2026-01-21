class CurrencyConvertor:
    def __init__(self,name,rate):
        self.name = name
        self.rate = rate

    def get_name(self):
        return self.name
    
    def get_rate(self):
        return self.rate
    
    def set_name(self,name):
        self.name = name

    def set_rate(self,rate):
        self.rate = rate

    def convertor(self,amount):
        self.amount = amount
        return self.name + " converted into " + str(self.rate * self.amount)
    
cc = CurrencyConvertor('USD',50)
print(cc.convertor(100))

cc.set_name('AUS')
cc.set_rate(70)

print(cc.convertor(100)) 
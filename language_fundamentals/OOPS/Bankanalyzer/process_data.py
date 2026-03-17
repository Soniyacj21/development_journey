from csv import DictReader
class TransitionAnalyzer:
    def __init__(self):
      fr=open("language_fundamentals\\OOPS\\Bankanalyzer\\bank_transactions_500_records.csv")
      self.transaction=list(DictReader(fr))
      print(len(self.transaction),"recod fount")
    def debit_transition(self):
       for t in self.transaction:
          if t.get("type")=="debit":
             print(t)


    def credit_transition(self):
       for t in self.transaction:
          if t.get("type")=="credit":
             print(t) 
    
    def high_value_tansation(self): #75000
        for t in self.transaction:
           if t.get("amount")>75000:
              print("more than 75000",t)
                 
analyse=TransitionAnalyzer()
analyse.debit_transition()             

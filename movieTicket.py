import unittest

def movieTicket(status:str,age:int,premium:bool):
    amount=0
    if status == 'general':
        amount=2000
    elif status == 'student':
        amount=1500
    else:
        return 'status error'
    if age>=60:
        amount=1400
    elif (age<6 and age>=3):
        amount=1000
    elif age<3 and age>=0:
        return 'cannot sell'
    elif age<0:
        return 'age error'
    else:
        pass
    if premium:
        amount += 1000
    return amount

class TestStringMethods(unittest.TestCase):
    def test1(self):
    #6 プレミアムシートは一席当たり追加で1000円
        self.assertEqual(movieTicket('general',50,True),3000)
        self.assertEqual(movieTicket('general',50,False),2000)
        self.assertEqual(movieTicket('student',18,True),2500)
        self.assertEqual(movieTicket('worker',20,True),'status error')
        self.assertEqual(movieTicket('general',60,True),2400)
        self.assertEqual(movieTicket('general',5,True),2000)
        self.assertEqual(movieTicket('general',2,True),'cannot sell')
        self.assertEqual(movieTicket('general',-9,True),'age error')

#7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
#8 チケットを買う人がいない場合エラーを出力する

if __name__ == "__main__":
    unittest.main()


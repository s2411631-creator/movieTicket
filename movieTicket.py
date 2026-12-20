import unittest

def movieTicket(ticket):
    #ticketは(status:str,age:int,premium:bool)の配列
    amount=0
    if ticket == []:
        return 'empty input'
    else:
        for i in ticket:
            i_amount=0
            if i[0] == 'general':
                i_amount=2000
            elif i[0] == 'student':
                i_amount=1500
            else:
                return 'status error'
            if i[1]>=60:
                i_amount=1400
            elif (i[1]<6 and i[1]>=3):
                i_amount=1000
            elif i[1]<3 and i[1]>=0:
                return 'cannot sell'
            elif i[1]<0:
                return 'age error'
            else:
                pass
            if i[2]:
                i_amount += 1000
            amount +=i_amount
        return amount

class TestStringMethods(unittest.TestCase):
    def test1(self):
    #7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
        a=[('general',50,True),('general',50,False),('general',60,True),('general',5,True)]
        self.assertEqual(movieTicket(a),9400)
        b=[('student',18,True)]
        self.assertEqual(movieTicket(b),2500)
    #8 チケットを買う人がいない場合エラーを出力する
        a=[]
        self.assertEqual(movieTicket(a),'empty input')
    #12 一枚でもエラーを含む入力や購入不可な入力があった場合、そのエラーメッセージを表示する
        c=[('general',50,False),('worker',20,True)]
        self.assertEqual(movieTicket(c),'status error')
        d=[('general',50,False),('general',2,True),('general',50,True)]
        self.assertEqual(movieTicket(d),'cannot sell')
        e=[('general',50,False),('general',-9,True),('general',50,True),('general',50,True)]
        self.assertEqual(movieTicket(e),'age error')

if __name__ == "__main__":
    unittest.main()


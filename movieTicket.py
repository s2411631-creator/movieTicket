import unittest

def movieTicket(status:str,age:int):
    amount=0
    if status == 'general':
        amount=2000
    elif status == 'student':
        amount=1500
    else:
        return 'Error'
    if age>=60:
        amount=1400
    elif (age<6 and age>=3):
        amount=1000
    elif age<3:
        return 'cannot sell'
    return amount

class TestStringMethods(unittest.TestCase):
    def test1(self):
    #1 一般のチケットは2000円
        self.assertEqual(movieTicket('general',70),1400)
    #2 身分が学生の場合、チケットは1500円
        self.assertEqual(movieTicket('student',3),1000)
    #9 身分が一般、学生以外の時はエラーを出力する
        self.assertEqual(movieTicket('worker',4),'Error')
    #3 年齢が60以上であれば、チケットは1400円
        self.assertEqual(movieTicket('general',62),1400)
    #4 年齢が6歳未満であればチケットは1000円
        self.assertEqual(movieTicket('general',5),1000)
    #5 年齢が3歳未満であればチケットを売ることはできない
        self.assertEqual(movieTicket('general',2),'cannot sell')
        self.assertEqual(movieTicket('student',2),'cannot sell')
        self.assertEqual(movieTicket('preschooler',2),'Error')

#6 プレミアムシートは一席当たり追加で1000円
#7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
#8 チケットを買う人がいない場合エラーを出力する
#10 年齢が6歳以上60歳未満の時は値引きや購入制限をされることはない
#11 年齢が負の値の場合はエラーを出力する

if __name__ == "__main__":
    unittest.main()


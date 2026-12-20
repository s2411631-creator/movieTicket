import unittest

def movieTicket(status:str,age:int):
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
    return amount

class TestStringMethods(unittest.TestCase):
    def test1(self):
    #1 一般のチケットは2000円
        self.assertEqual(movieTicket('general',59),2000)
    #2 身分が学生の場合、チケットは1500円
        self.assertEqual(movieTicket('student',6),1500)
    #9 身分が一般、学生以外の時はエラーを出力する
        self.assertEqual(movieTicket('worker',20),'status error')
    #3 年齢が60以上であれば、チケットは1400円
        self.assertEqual(movieTicket('general',60),1400)
    #4 年齢が6歳未満であればチケットは1000円
        self.assertEqual(movieTicket('general',5),1000)
    #5 年齢が3歳未満であればチケットを売ることはできない
        self.assertEqual(movieTicket('general',2),'cannot sell')
    #10 年齢が6歳以上60歳未満の時は値引きや購入制限をされることはない
        self.assertEqual(movieTicket('general',35),2000)
    #11 年齢が負の値の場合はエラーを出力する
        self.assertEqual(movieTicket('general',-4),'age error')

#6 プレミアムシートは一席当たり追加で1000円
#7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
#8 チケットを買う人がいない場合エラーを出力する

if __name__ == "__main__":
    unittest.main()


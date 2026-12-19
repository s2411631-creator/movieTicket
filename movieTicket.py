import unittest

def movieTicket(status:str):
    if status == 'general':
        return 2000
    elif status == 'student':
        return 1500
    else:
        return 'Error'

class TestStringMethods(unittest.TestCase):
    def test1(self):
    #1 一般のチケットは2000円
        self.assertEqual(movieTicket('general'),2000)
    #2 身分が学生の場合、チケットは1500円
        self.assertEqual(movieTicket('student'),1500)
    #9 身分が一般、学生以外の時はエラーを出力する
        self.assertEqual(movieTicket('worker'),'Error')


#3 年齢が60以上であれば、チケットは1400円
#4 年齢が6歳未満であればチケットは1000円
#5 年齢が3歳未満であればチケットを売ることはできない
#6 プレミアムシートは一席当たり追加で1000円
#7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
#8 チケットを買う人がいない場合エラーを出力する

if __name__ == "__main__":
    unittest.main()


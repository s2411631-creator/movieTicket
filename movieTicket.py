import unittest

def movieTicket(status:str)->str:
    if status == 'general':
        return 2000

class TestStringMethods(unittest.TestCase):
    #1 一般のチケットは2000円
    def test1(self):
        self.assertEqual(movieTicket('general'),2000)


#2 身分が学生の場合、チケットは1500円
#3 年齢が60以上であれば、チケットは1400円
#4 年齢が6歳未満であればチケットは1000円
#5 年齢が3歳未満であればチケットを売ることはできない
#6 プレミアムシートは一席当たり追加で1000円
#7 複数人のチケットを同時に買うことができ、全員分のチケットの合計金額を出力する
#8 チケットを買う人がいない場合エラーを出力する

if __name__ == "__main__":
    unittest.main()


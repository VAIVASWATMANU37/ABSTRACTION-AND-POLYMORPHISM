from abc import ABC,abstractmethod
class CLK_GTR_LMGTP(ABC):
    def print(self,x):
        print("PASSED VALUE-> ",x)
    @abstractmethod
    def task(self):
        print("WE'RE INSIDE CLK GT-R LMGTP!!!!!!!!!!!!!!!")
class PORSCHE911GT1(CLK_GTR_LMGTP):
    def task(self):
        print("WE'RE INSIDE PORSCHE911GT1!!!!!!!!!!!!!!!")
nissan_motorsports_GT2_GT_R = PORSCHE911GT1()
nissan_motorsports_GT2_GT_R.task()
nissan_motorsports_GT2_GT_R.print(100)
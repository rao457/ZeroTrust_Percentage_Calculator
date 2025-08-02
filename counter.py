from utils import intChecker


class Counter:
    def counter(self,total, obtained):
        if(intChecker(total) and intChecker(obtained)):
            total = int(total)
            obtained = int(obtained)
            
            return True, f" Percentage: {round((obtained/total) * 100, 2)}%"
        else:
            return False, "Please enter valid integers"
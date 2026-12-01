class Solution:
    def binarystr(self,index,lst,result):
        if index>=len(lst):
            result.append("".join(lst)) 
            return
        lst[index]="0"
        self.binarystr(index+1,lst,result)
        lst[index]="1"
        self.binarystr(index+1,lst,result)
        lst[index]="0"

    def binstr(self, n):
        result = []
        lst = ["0"]*n
        index = 0
        self.binarystr(index,lst,result)
        return result

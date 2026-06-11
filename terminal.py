 

import os 
import time
import shelve
os.system('') # tells the console to use os operations for colours
# msvcrt for keyboard adder

class editor :
    
    def linenumeber(self,Number):
        str_num =  str(Number)
        len_num = len(str_num)
        if len_num <= 6:
            return (' ' * ( len_num - 6 ))+''
        elif len_num > 5 :
            return str_num[1] + '0^' + len_num + '+' + str_num[len_num]


    def EditableText(self,l1,l2,EditNumber,SubDone='incomplete') : # incomplete need ader numb
        os.system("cls") 
        print(l1)
        print(l2 ,end='')
        print("\033[A",end = '')
        NewEditedLine = input(f"[{EditNumber}]")
        os.system("cls")
        NewDoneCode =  l1 + NewEditedLine + l2 
        print(NewDoneCode)
        return NewDoneCode 

    def NewLine(self,num): #incomplete
        new = input(f"[{num}]")
        return new
    def NewlineLoop(self): #incomplete
        LineNum = ...
    def CodeSaveProgram(self,Stated:bool,StatedAs:str =''):
        if Stated: StatedAs = input("[+]program name :")
        else : pass
        

        
        return None

    def NewCode(self,type='',sub_take='sign') :
        newcodename = input("[+]user: ") + '\n'

        if type == '': native = f"editor:{newcodename}:defult "
        else : native = f"editor:{newcodename}:{type}"

        newcoder = '' # repalce with editor "newline_loop" function
        SignIsTrue = False
        while SignIsTrue == False:
            newcodesign = input("[+] sign: ") + '\n'
            if newcodename.lower() == newcodesign.lower():
                SignIsTrue == True
                print("new user asign")
            else : print(newcodename ,"is unsign", newcodesign)
        
        return native + newcoder + newcodesign
    def editor_main(self) : 
        Code =self.NewCode()
        AskForSave = input("save the project <y/n>")
        if AskForSave == "y" : 
            pass
        # need e2ee later

def convert( s: str, numRows: int) -> str:
        re = [[] for i in range(numRows)]
        pos = 0
        depos = False
        for i in s :
            # pos chanegs
            if depos : pos -= 1
            else : pos += 1
            if pos == numRows -1 or pos == 0:
                depos = not depos
            # adder
            print(pos,len(re))
        return re
convert("a",1)


# Red Text: \033[31mGreen Text: \033[32mYellow Text: \033[33mBlue Text: \033[34mPurple Text: \033[35mCyan Text: \033[36m


# l1 = "" tiem betweens
# l2 = "hey2"
# print("hey")
# print(l1)
# print(l2 ,end = '')
# print("\033[A",end = '>')
# input1 = input(">")
# input("\033[D hi")
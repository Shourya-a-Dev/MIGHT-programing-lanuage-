import time
import os
import sys

# notes for ppl (if any) trying to read my code SubDone is a placeholder for functions that i planned but didnt complete yet
# if any function doesnt have a SubDone it is fully complete
class newcode() :
    '''takes 2 arg'''
    commands = {}
    var = {}
# defs 
    
    def Plan(self,arg:str,func): #incomplete
        if arg not in self.commands :
            self.commands[arg] = func
        else :
            print(f"function {arg} is un-asigned")

    def VariableDecoder(self,arg:str,SubDone=''): #incomplete
        a = arg.find("var")
        print(a)

    def StatedFunction(self,arg,func,SubDone=''): #incomplete
        return None
    
    def LineFunction(self,arg,SubDone='') : #incomplete
        return None
    
    def Decoder(self,arg:str,SubDone ='') : #incomplete
        Rnpriority = 0
        
        for line in arg.split() :
            
#var per line 
            
            line = str
            str(line.replace("    ","1"))
            PriorityNumber = 0

            for LimitedUseFor1 in line :
                if LimitedUseFor1 == '1' :
                    PriorityNumber += 1
                else : break
            line = str(line.replace("1",'') + PriorityNumber + r'%#tab')
            line = str
            if not line.startswith("func") or line.startswith("var") or line.startswith("if" or "else" or "loop"):
                context = self.LineFunction(line)
            elif line.startswith("var") :
                context = self.VariableDecoder(line)
            elif line.startswith("func"):
                ... #new function creator tba
            elif line.startswith("if" or "else"):
                ... #tba
            elif line.startswith("loop"):
                ...#tba

            else : "new"
        return context
            

    

    def Runtime(self,arg ,SubDone=''): #
        
        arg = list(arg.strip().split("\n"))
        store = ["0,0"]
        for line in arg:

            line = str(line)

            line.replace("      ","")
            
            if line.startswith("!!"):
                self.var(line)
            elif line.startswith("var") or line.startswith("!"):
                store.append(None) #none = x=op?
            else:pass

            content = line #useless variable change

            try :
                start = line.find('(') + 1
                end = line.rfind(')') 
                content = line[start:end].replace('"',"")
                line = line[:line.find("(")]
            except AttributeError : pass
            
            try :
                start = line.find("=") +1
                content2 = line[start:]
            except AttributeError : pass

            # function statement
            
            if len(store) == 2 :
                if store[1].startswith("!"):
                    self.var[store[1]] #= c
                    store.pop(store[1])
            else:pass
            
            
            
            
    
# newcode

# main
nc = newcode()
nc.Plan("say",print)


# testing ----------

print(str(sys.argv[2]))

# goals line by line [must complete per line] 
# 1. variable decoder 
# takes line to decode store or change any variable
# 2. function decoder sub types 
# function takes 3 form 
# type 1 - statements
# type 2 - arry and args
# type 3 - events 
# 3. storage and memory
# stores variable as set
# prevent data leaks-
# 4. function decoder executer
# executes the functions-
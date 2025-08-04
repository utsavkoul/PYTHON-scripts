'''def noofmoves(arr,startingpoint,destipoint,moverule):
  count=0
  for in in range(len(arr)):
    for j in range(len(arr)):
      if i,j == startingpoint:
        if i<destipoint[1]:
          i++
          
          else:
            j++
        count++
        return count   

'''
import pandas as pd
def expression(word):
  operator={"add":"+","sub":"-","mul":"*","rem":"%","pow":"^"}
  operand={"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9}
  for i in word:
    print()
    if i.isin(operator):
        print(operator[i])
        
        print(operator[i])

    else:
         
       newi = i.replace("c","")
       if newi.isin(operand):
           print(operand[i])


def expressionarr(operatorarr,operandarr):
  expressionarr=0
  for i in operandarr:
    expressionarr.append(i)
    for j in operatorarr:
      expressionarr.append(j)
    

  print(expressionarr)

expression("add oneconecone")
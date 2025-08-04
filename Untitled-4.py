def is_leap(year):
    leap = False
    if year%4 ==0:
       if year%100==0:
          if year%400==0:
             leap=true")
          else:
              print("False")
       else:
           print("true")
    else:
       print(leap)
#year = int(input())
print(is_leap(1990))
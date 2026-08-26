
#============================= Break and Continue Statement ============================

#1. print 1 to 5 using while
# num=1
# while num<=5:
#     print(num)
#     num+=1

#2. print 1 to 10, but stop 5.
# a=1
# while a<=10:
#     if a==5:
#        a+=1
#        break
#     print(a)
#     a+=1

#3. print 1 to 10, but skip 5
# num=1
# while num<=10:
#     if num==5:
#         num+=1
#         continue
#     print(num)
#     num+=1

#4. print 1 to 5 and stop at 3.
# a=1
# while True:
  
#     if a<=10:
#         if a==3:
           
#             break
#         print(a)
    
#         a+=1

#5. skip number 3 and print 1 to 5.
# a=1
# while True:
#     if a<=5:
#         if a==3:
#             a+=1
#             continue
#         print(a)
#         a+=1

#6. print 1 to 10 and stop at 7.
# a=1
# while True:
#     if a<=10:
#         if a==7:
#             break
#         print(a)
#         a+=1

#7. print 1 to 10 and skip 2 and 5
# num=1
# while True:
#     if num<=10:             
#         if num==2 or num==5:          
#             num+=1             
#             continue
#         print(num)
#         num+=1

#8. print 1 to 10 and stop at 4.
# s=1
# while True:
#     if s<=10:
#         if s==4:
#             break
#         print(s)
#         s+=1

#9. skip number 5 and print 1 to 8.
# a=1
# while a<=8:
#     if a==5:
#         a+=1
#         continue
#     print(a)
#     a+=1

#10. print number until 6.    
# a=1
# while a<=10:        
#         if a==6:
#             break
#         print(a)
#         a+=1

#11. skip 4 and 6.
# a=1
# while True:
#     if a<=10:
#         if a==4 or a==6:
#             a+=1
#             continue
#         print(a)
#         a+=1

#12. stop when number becomes 8.
# a=1
# while a<=10:
#     if a%2==0:
#         if a==8:           
#             break
#         print(a)
        
#     a+=1

#13. print only odd numbers from 1 to 10 using continue.
# num=1
# while True:
#     if num<=10:
#         if num%2!=0:
#             num+=1
#             continue
#         print(num)
#         num+=1

#14. print only even number from 1 to 10.
# a=1
# while a<=10:
#     if a%2!=0: 
#         a+=1
#         continue
#     print(a)    
#     a+=1

#15. skip multiples of 3 from 1 to 15.
# a=1
# while True:
#     if a<=15:
#         if a%3==0:
#             a+=1
#             continue
#         print(a)
#         a+=1

#16. stop when a number is divisible by 5.
# num=1
# while num<=10:
#     if num%5==0:
#         break
#     print(num)
#     num+=1

#17. print 1 to 20, skipping 10.
# count=1
# while True:
#     if count<=20:
#         if count==10:
#             count+=1
#             continue
#         print(count)
#         count+=1

#18. print 1 to 20, and stop 15.
# num=1
# while num<=20:
#     if num==15:
#         break
#     print(num)
#     num+=1

#19. skip even numbers and stop at 15.
# a=1
# while a<=20:
#     if a==15:
#             break
#     if a%2!=0:
#         a+=1
#         continue    
#     print(a)
#     a+=1

#20. skip multiples of 4 from 1 to 20.
# a=1
# while True:
#     if a<=20:
#         if a%4==0:
#             a+=1
#             continue
#         print(a)
#         a+=1

#21. stop at the first multiple of 7.
# a=1
# while a<=100:
#     if a%7==0:
#         print(a)
#         break
#     a+=1

#22. skip 3,6 and 9.
# num=1
# while num<=10:
#     if num%3==0 or num%6==0 or num%9==0:
#         num+=1
#         continue
#     print(num)
#     num+=1

#23. print odd numbers and stop at 15.
# a=1
# while a<=20:
#     if a==15:
#         break
#     if a%2==0:
#         a+=1
#         continue
#     print(a)
#     a+=1
    
#24. skip number divisible by 3 and 5.
# a=1
# while a<=50:
#     if a%3==0 or a%5==0:
#         a+=1
#         continue
#     print(a)
#     a+=1

#25. keep taking numbers until the user enters 0.
# num=int(input("Enter The Number for exit 0:"))
# while True:
#     if num==0:
#         break
#     print(num)
# print("Exit")

#26. keep taking numbers, but skip negative numbers, stop at 0.
# while True:
#     num=int(input("Enter The Number:"))
#     if num==0:
#         break
#     if num<0:
#         continue
#     print(num)

#27. print numbers from 1 to 50, skip multiples of 5, stop at 30.
# a=1
# while a<=50:
#     if a==30:
#         break
#     if a%5!=0:
#         a+=1
#         continue
#     print(a)
#     a+=1

#28. print only nubers divisible by 3 from 1 to 30, stop at 24.
# i=1
# while True:
#     if i<=30:
#         if i==24:
#             break
#         if i%3!=0:
#             i+=1
#             continue
#         print(i)
#         i+=1

#29. keep asking for a password until it is correct.
# password=input("Enter The Password:")
# while True:
#     if password=="Sanskar":
#         print("Correct")
#         break
#     if password==False:
#         password+=1
#         continue
#     print("Not Correct")
#     break

#30. print 1 to 30, skip even numbers, stop at 25.
# num=1
# while num<=30:
#     if num==25:
#         break
#     if num%2==0:
#         num+=1
#         continue
#     print(num)
#     num+=1

#================================== Thank You !! ==================================


    

        
    
    
# Write a Python program that takes a list of transaction amounts where:

# positive numbers = credit
# negative numbers = debit

# Return:

# total credit
# total debit
# final balance
# count of credits
# count of debits
import ast
user_input= ast.literal_eval(input())
credit,debit,balance,count_of_credits,count_of_debits=0,0,0,0,0
for i in range(len(user_input)):
    if(user_input[i]>0):
        credit+=user_input[i]
        count_of_credits+=1
    elif(user_input[i]<0):
        debit+=abs(user_input[i])
        count_of_debits+=1
    balance+=user_input[i]
print("credit :" , credit)
print("debit :" , debit)
print("balance : " , balance)
print("count_of_credit: " , count_of_credits)
print("count_of_debit :" , count_of_debits)
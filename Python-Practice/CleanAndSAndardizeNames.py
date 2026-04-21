# Write a Python program that takes a list of names and:

# removes leading/trailing spaces
# removes empty values
# converts names to proper case
# removes duplicates
# preserves final clean values in output
import ast
user_input = input()
user_input = ast.literal_eval(user_input)
set1=set()
for i in range(len(user_input)):
    if(user_input[i]!=None):
        r=user_input[i].strip()
        r=r.title()
        if(r!=''):
            set1.add(r)
print(set1)
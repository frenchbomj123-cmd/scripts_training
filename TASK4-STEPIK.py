""" 

На вход программе подаётся строка, содержащая английский текст. 
Напишите программу, которая подсчитывает общее количество артиклей: a, an, the.

"""

string = """William Shakespeare was born in the town of Stratford, 
England, in the year 1564. When he was a young man, Shakespeare moved to the city of London, 
where he began writing plays. His plays were soon very successful, 
and were enjoyed both by the common people of London and also by the rich and famous. 
In addition to his plays, Shakespeare wrote many short poems and a few longer poems. 
Like his plays, these poems are still famous today."""

count = 0
for word in string.split():
    if "a" == word:
        count+=1
    if "an"== word:
        count+=1
    if "the" == word:
        count+=1

print(f"Общее количество артиклей: {count}")
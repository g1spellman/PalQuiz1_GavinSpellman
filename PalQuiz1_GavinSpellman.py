Pal_file=open("PALquiz2.txt", "r")
Pal_lines=Pal_file.readlines()
for line in Pal_lines:
    line_data = line.strip().split('+')
#Varibles
    state=(line_data[0])
    twenty_pop=int(line_data[1])
    twentyfour_pop=int(line_data[2])
    pop_change = twenty_pop - twentyfour_pop
#Find greatest and least
    if pop_change < -2000000:
            print (f"The state {state} has the greatest population loss with {pop_change}.")
    elif pop_change > 150000:
            print (f"The state {state} has the greatest population gain with {pop_change}.")

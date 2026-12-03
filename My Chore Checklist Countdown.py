total_chores=4
original_count=total_chores
print(f"you have{original_count} chores to finish today!\n")

completed_count=0
chore_num=1

while chore_num <= total_chores:

    if chore_num==1: next_chore ="make your bed"
    elif chore_num==2: next_chore ="feed the pet"
    elif chore_num==3: next_chore ="take out the trash"
    else: next_chore ="wash the dishes"

    answer=input(f"have you finished:{next_chore}? (yes/no):")

    if answer =="yes":
        completed_count +=1
        chore_num +=1
        print("great job! chore completed.")
    else:
        print("okay,finish it and check again!")

    print("chores remaining:", total_chores - completed_count)
    print()

print("===== all chores completed! =====")
print("great work finishing your entire cheacklist today!\n")

print("now let's safty peek at an infinite loop...")
test_value=0
safty_counter=0
while test_value <=0:
    print("this condition never changes, so this would run forever!")
    safty_counter +=1
    if safty_counter==3:
        print("(stopping here on purpose - a real infinite loop never stops on its own!)")
        break
    print("\n=====chore cheacklist summary=====")
    print("chores assigned today:", original_count)
    print("chores completed:", completed_count)
    print("chores reamining:", total_chores- completed_count)
    print("========================================================")
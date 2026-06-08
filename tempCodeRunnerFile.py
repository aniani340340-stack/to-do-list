print("There are the certain actions that you able tp perform:")
print("1.view tasks\n2.add tasks\n3.remove tasks")
print("if you want to exit please type any other number")
count=0
while True:
    while True:
        try:
            action=int(input(" please type the action you have to do: "))
            break
        except ValueError:
            print("please type the correct action")
            continue
    if action==1:
        with open("to_do_list.txt") as file:
            visible_tasks=file.read()
            print(visible_tasks)
    elif action==2:
        with open("to_do_list.txt","a") as file:
            while True:
                task=input("please tell me the task that you have to write please enter to leave")
                if  task=="":
                    break  
                else:
                    count+=1
                    file.write(f"{count}.{task}\n")
    elif action==3:
        with open("to_do_list.txt","r") as file:
            list_=[]
            for line in file:  
                line=line.strip()
                list_.append(line)
            while True:    
                try:
                    index_=int(input("please write the task number to remove")) 
                    print(list_)   
                    list_.pop(index_-1)
                    count-=1 
                    print(list_)
                    break
                except IndexError:
                    print("please write valid index prsent in the list")
                    continue     
        with open("to_do_list.txt","w") as file:
            for line in list_:
                file.write(f"{count}.{line}\n")
                count+=1
    else:
        break
                           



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
        list2=[]
        with open("to_do_list.txt") as file:
            for line in file:
                lines=line.strip()
                list2.append(lines)
            if len(list2) == 0:
                print("---No tasks available--")    
            else:
                for index,value in enumerate(list2,start=1):    
                    print(f"{index}.{value}")
    elif action==2:
        with open("to_do_list.txt","a") as file:
            while True:
                task=input("please tell me the task that you have to write please enter to leave")
                if  task=="":
                    break  
                else:
                    file.write(f"{task}\n")
    elif action==3:
        with open("to_do_list.txt","r") as file:
            list_=[]
            for line in file:  
                line=line.strip()
                list_.append(line)
            while True:    
                try:
                    if len(list_) == 0:
                        print("---No tasks available---")
                        break
                    else: 
                        for index,value in enumerate(list_,start=1):    
                            print(f"{index}.{value}")
                    index_=int(input("please write the task number to remove"))   
                    list_.pop(index_-1)
                    break
                except IndexError:
                    print("please write valid index prsent in the list")
                except ValueError:
                    print("please write valid value of the index")    
                    continue     
        with open("to_do_list.txt","w") as file:
            for line in list_:
                file.write(f"{line}\n")
                
    else:
        break
                           



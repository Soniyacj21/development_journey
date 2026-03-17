#H =holiday
#P =present
#O =online
attendence=['H','P','P','P','P','P','H']  
attendence[4]='H'
print(attendence)  
 
for att in attendence:
    print(att) 

holi_count=0
pre_count=0
for at in attendence:
    if at=='H':
        holi_count+=1
    elif at=='P':
        pre_count+=1
print(f"holiday count : {holi_count}")
print(f"holiday count : {pre_count}")     
            
 

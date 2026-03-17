"""
 COLLECTION:USE TO  STORE + ORGANIZE  GROUP OF OBJECTS

 LIST
 TUPLE
 SET
 DICTIONARY
 STRING


 COLLECTION NAME      DEFINE|CREATE                 MUTABLE               OREDERD      DUPLICATE ALLOWED    METHOD        
 
  STRING                NAME=''                     IMMUTABLE              ORDERD          YES              capitalize()
                        NAME=""                                                                             casefold()
                        NAME=""" """     
                        
  LIST                 VARIABLE_NAME=[]              MUTABLE               ORDERD          YES               append()
                       LST=LIST()                    v_name[index]=""

  TUPLE                VARIABLE_NAME=(  ,)           IMMUTABLE             ORDERD          YES                           

  SET                  VARIABLE_NAME={VALUE}
                       VARIBLE_NAME=SET() EMPTY SET  IMMUTABLE               UNORDERD        NO
                                                    (CAN CHNAGE BY METHOD) 
  DICTIONARY           VARIABLE_NAME={"KEY":VALUE}


"""
           # 0       1      2       3        4
food_logs=["meals","dosa","shake","meals","oats"]
print(food_logs)
food_logs[3]="biriyani"
print(food_logs)
print(food_logs[4])

for i in range(0,5):       #index based
    print(food_logs[i])


for f in food_logs:
    print(f)    

  
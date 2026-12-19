import sys
name="quill"
tasks=0
personaltasks=0
filename="todo.txt"
if len(sys.argv)>=2:
 filename=sys.argv[1]
 if len(sys.argv)>=3:name=sys.argv[2]
f=open(filename)
for x in f.readlines():
 line=""
 current=""
 state=0
 if not x[0]=="#":
  for y in x:
   if y=="\n":break
   if state==1:current=current+y
   if y=="-":state=1
   if state==0:line=line+y
  if current==name:
   print("*"+line)
   personaltasks+=1
  elif current=="":
   print(line)
   tasks+=1
f.close()
print("Total tasks: %d\tPersonal tasks %d" %(tasks,personaltasks))
[kitsu@Slim ~]$ cat /com/todo.py 
import sys
name="quill"
tasks=0
personaltasks=0
filename="todo.txt"
if len(sys.argv)>=2:
 filename=sys.argv[1]
 if len(sys.argv)>=3:name=sys.argv[2]
f=open(filename)
for x in f.readlines():
 line=""
 current=""
 state=0
 if not x[0]=="#":
  for y in x:
   if y=="\n":break
   if state==1:current=current+y
   if y=="-":state=1
   if state==0:line=line+y
  if current==name:
   print("*"+line)
   personaltasks+=1
  elif current=="":
   print(line)
   tasks+=1
f.close()


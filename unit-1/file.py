import os

#1.Create and Open a file in write mode
file_name="test_file.txt"
with open(file_name,"w") as file:
    file.write("Hello, this is a test file.\n")
    file.write("Python file handling example.\n")
    
#2. Read the file
with open(file_name,"r") as file:
    content =file.read()
    print("File Content:\n",content)
    
#3.Append Data to the file
with open(file_name,"a") as file:
    file.write("Appending a new line.\n")
    
#4.Read Again to Check Appended Data 
with open(file_name,"r") as file:
    content=file.read()
    print("\nUpdated File Content:\n",content)
    
#5.Delete the File        
os path
    
1.Incase if the message has rupees instead of Rs. or INR. then it is Not Found because 
all Indian Bank messages has Rs. or INR in it not rupees
2.If another bank uses rupees then it results Not Found
3.I have masked UPI referance numbers -XXXXXXXXXX, mobile numbers -XXXXXXXXXX, names - FIRSTNAME SECONDNAME, and also email ids-emailid@icici so we can keep the details private and dont leak 
4.I am keeping the Merchants name cause model need to learn them aswell
5.Kept maskfunction file in .gitignore cause it has people name and also their email id while masked .
6.Made a fake mask function so people can see how i masked data
7.Got date and person whom we paid to in separate columns using handwritten rules 
8.Date fails when it is in different formate even though date is in message cause of different pattern
9.Same applies for person also , if there is nan we convert it to Not Found
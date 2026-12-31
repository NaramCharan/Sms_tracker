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
10.Names are difficult cause in credited message name is placed different while in debited even though i have tried to get full name using fullstop as stopping point i am getting whole message so DistilBert will solve this messy name problem 
11.Got 14 correct out of 20 around 0.7 accuracy using regex
12.This is the baseline we should beat with other models 
13. Labelling:
        i:Split on spaces
        ii:Split Rs.234.00 as Rs. and 234 so we can separate amount
        iii:Split NAME. as NAME and . so we can get name of merchant 

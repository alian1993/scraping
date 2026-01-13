import re
import pandas as pd



output = {}
text =''
email_pattern = re.compile(r'([A-Za-z0-9]+[.-_])*[A-Za-z0-9]+@[A-Za-z0-9-]+(\.[A-Z|a-z]{2,})+')

inF= pd.read_excel('data_out.xlsx').T

inFile = inF.to_dict()





for i in range(0,len(inFile)):
    print('\n\nADD NUMBER : '+ str(i+1)+'\n\n')
    with open("./text_files/file"+str(i+1)+".txt") as file:
        text = file.read()
    
    print(text)
    phone = ''
    email = ''

    match_phone = re.search('[\(]?[\d]{3}[\)]?[\-\s\.]?[\d]{3}[\-\s\.]?[\d]{4}',text)
    

 

    if match_phone:
        print(match_phone.group(0))
        phone = match_phone.group(0)
        if i+1 not in [1772,1869]:
            match_email = re.search(email_pattern,text)
            if match_email:
                print(match_email.group(0))
                email = match_email.group(0)
    
    output[i+1]={'weblink': inFile[i]['weblink'],'price':inFile[i]['price'],
                 'owner name':inFile[i]['owner name'],'address':inFile[i]['address'],'maplink':inFile[i]['maplink'],
                 'phone':inFile[i]['phone'],'phone2':phone, 'email':email}

   

df = pd.DataFrame(output).T
df.to_excel('all_info.xlsx')
    


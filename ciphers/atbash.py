AlPHABET = "abcdefghijklmnopqrstuvwxyz"

def encrypt(text,key =None):
    encrypted =""
    for ch in text:
    
        
        if ch.islower():
            j =AlPHABET.index(ch)
            

            holder = AlPHABET[-(j+1) %26]
            encrypted= encrypted+holder
                    
                    
        elif ch.isupper():
        
            j = AlPHABET.index(ch.lower())
            
            
            holder = AlPHABET[-(j+1) %26]
            encrypted= encrypted+holder.upper() 
                
                
        else:encrypted+=ch
    
    return encrypted
    
def decrypt(text: str, key=None) -> str:
    return(encrypt(text))


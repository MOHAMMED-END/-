import random 
HANG = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
ashoey=["lion", "elephant", "donkey", "turtle", "dog"]
kyar=random.choice(ashoey)
totl=6
man=6-totl
hla=[]
sarab=["_"]*len(kyar)
print ("""
《printWelcome to the game {HANGMAN} 》
**********************************""")
print (HANG[0])

print (" ".join(sarab)) 
while totl != 0 and "_" in sarab: 
    
    tkmyn=input ("Guess a letter: ").lower ()
    
    if tkmyn in kyar:
        for H in range (len (kyar)):
            if tkmyn == kyar[H]:
                sarab[H]=tkmyn
                
    else:
        if tkmyn in hla:
            print (f"I've already entered the letter{tkmyn}")
            
        else:
            hla.append(tkmyn)
            totl-=1
            man=6-totl
            print (HANG[man])
    print (sarab)
if "_" not in sarab :
    print ("""
    
    ************
    YOU 🏁 WON
    ************""")
    
else:
    print ("""
    **************
    GAME 🎮 AOVR
    **************
    """)
    print (HANG[-1])
    
        
        
        
        
        
        
        
        
        
        
    
    
    
    





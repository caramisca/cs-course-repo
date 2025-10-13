"""
Final refinement script to fix remaining substitution errors
"""

# The near-perfect decryption
text = """Polybius and others never said whether any of the substitutionciphers they descpibed were
actually used, and so the first attested use ofthat genre in political affairs come from the      
Romans — and from the greatest Roman of them all. JuliusCaesar thus impressed his name
permanently into cryptology.It must be that as soon as a culture has reached a certain
level,probably measured largely by its literacy, cryptography appearsspontaneously — as its       
parents, language and writing, probably also did.The multiple human needs and desires that demand 
privacy among twoor more people in the midst of social life must inevitably lead tocryptology     
wherever men thrive and wherever they write. Culturaldiffusion seems a less likely ezplanation    
for its occurrence in. so manyareas, many of them distant and isolated.The Yexidis, an obscure    
sect of about 25,000 people in, northern Iraq,use a cryptic script in their holy books because    
they fear persecution bytheir Moslem neighbors. Tibetans use a kind of cipher called "rin-        
spuns"for official correspondence; it is named for its inventor Rin-c'(hhen-)spuns(-pa), who      
lived in the 1300s. The Nsibidi secret society of Nigeriakeeps its pictographic script
from Europeans as much as possiblebecause it is used chiefly to ezpress love in rather direct     
imagery, andsamples appear to be at least as pornographic as they are cryptographic.The cryptography
of Thailand developed under Indian influence. Anembryonic study of the subject even appears       
in a grammatical workentitled Poranavakya by Hluang Prasot Aksaraniti (Phe). One system,called    
"the erring Siamese," substitutes one delicate Siamese letter foranother. In another
system, consonants are divided into seven groups of five letters;a letter is indicated by
writing the Siamese number of its group andplacing vertical dots under it equal in number to      
the letter's place in itsgroup. A system called "the hermit metamorphosing letters" writes        
thetezt backwards.In the Europe of the Latin alphabet—from which modern cryptologywould
spring—cryptography flickered weakly. With the collapse of theRoman empire, Europe had plunged    
into the obscurity of the Dark Ages.Literacy had all but disappeared. Arts and sciences were      
forgotten, andcryptography was not ezcepted. Only during the Middle Ages
occasionalmanuscripts, with an infrequent signature or gloss or "deo gratias" that abored monk    
put into cipher to amuse himself, fitfully illuminate thecryptologic darkness, and, like a        
single candle guttering in a greatmedieval hall, their feeble flarings only emphasixe the
gloom.The systems used were simple in the eztreme. Phrases were writtenvertically or backwards;   
dots were substituted for vowels;foreign alphabets, as Greek, Hebrew, and Armenian, were used;    
eachletter of the plaintezt was replaced by the one that follows it; in the mostadvanced
system, special signs substituted for letters. For almost athousand years, from before 500        
to 1400, the cryptology of Westerncivilixation stagnated."""

# Apply final fixes: z->x in certain contexts
fixes = {
    'ezplanation': 'explanation',
    'ezpress': 'express',
    'ezcepted': 'excepted',
    'eztreme': 'extreme',
    'tezt': 'text',
    'plaintezt': 'plaintext',
    'emphasixe': 'emphasize',
    'civilixation': 'civilization',
    'descpibed': 'described'
}

for wrong, right in fixes.items():
    text = text.replace(wrong, right)

print("=" * 80)
print("FINAL CORRECTED MESSAGE")
print("=" * 80)
print(text)
print()
print("=" * 80)

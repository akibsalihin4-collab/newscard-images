import sys,json,os
sys.path.insert(0,'/home/user/newscard-images/assets/reel')
os.chdir('au')
from tts_natural import narrate
L=[("This footballer joined Leicester City... at just seven years old.",'hook'),
("He stayed for twenty-one years.",'fact'),
("In 2021, he won the FA Cup.",'hook'),
("Meet Hamza Choudhury.",'hook'),
("Born in England, with family roots in Habiganj, Sylhet.",'fact'),
("He played for England's under twenty-ones. His dream was the senior team.",'fact'),
("Then, he got a Bangladeshi passport.",'hook'),
("In March 2025, he made his debut for Bangladesh, against India.",'fact'),
("Ten weeks later, he scored his first goal. In Dhaka.",'hook'),
("From a seven-year-old in Leicester, to the red and green of Bangladesh.",'close'),
("Follow us, for more stories like this.",'close')]
narrate(L,'af_heart','voice.wav',gaps=[.05,.05,.25,.1,.1,.1,.1,.1,.2,.1])

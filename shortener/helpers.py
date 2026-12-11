from string import ascii_letters, digits
from random import choice


strings = ascii_letters + digits + "-_"


def create_link_code(len: int= 16) -> str:
     l = [choice(strings) for _ in range(16)  ]
     return "".join(l)

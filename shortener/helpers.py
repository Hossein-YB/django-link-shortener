from string import ascii_letters, digits
from secrets import choice


strings = ascii_letters + digits + "-_"


def create_link_code(len: int= 16) -> str:
     l = [choice(strings) for _ in range(len)  ]
     return "".join(l)


from Crypto.Util.number import long_to_bytes, bytes_to_long
num = 11515195063862318899931685488813747395775516287289682636499965282714637259206269
msg = long_to_bytes(num)

print(msg)
print(msg.decode())
# 'r'	Read mode (default). File must already exist.
# 'w'	Write mode. Creates a new file or overwrites existing file.
# 'x'	Create mode. Creates a new file, errors if file exists.
# 'a'	Append mode. Writes at the end of file.
# 'b'	Binary mode (images, videos, etc.).
# 't'	Text mode (default for text files).
# '+'	Read + Write mode.


f = open('Raisa.txt', "R")
data = f.read()
print(data)

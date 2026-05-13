Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype conversions
>>> int(8)
8
>>> int(4.5)
4
>>> int("hi")
Traceback (most recent call last):
  File "<pyshell#3>", line 1, in <module>
    int("hi")
ValueError: invalid literal for int() with base 10: 'hi'
>>> int(4+9j)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int(4+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> float(7.7)
7.7
>>> float(6)
6.0
>>> float("hi)
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> float("hi")
...       
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    float("hi")
ValueError: could not convert string to float: 'hi'
>>> str("hi")
...       
'hi'
>>> str(7)
...       
'7'
>>> str(7.8)
...       
'7.8'
>>> str(True)
...       
'True'
>>> str(False)
...       
'False'
>>> str(4+9j)
...       
'(4+9j)'
bool(True)
      
True
bool(False)
      
False
bool(7.8)
      
True
bool(6)
      
True
int(True)
      
1
int(False)
      
0
float(True)
      
1.0
float(False)
      
0.0
complex(8)
      
(8+0j)
complex(8+5j)
      
(8+5j)
complex("sasi")
      
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    complex("sasi")
ValueError: complex() arg is a malformed string
complex(7j)
      
7j
complex(7j+8)
      
(8+7j)

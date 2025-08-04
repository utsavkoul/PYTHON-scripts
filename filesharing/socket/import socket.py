import socket
			 

# next create a socket object 
s = socket.socket()		 
print ("Socket successfully created")

# reserve a port on your computer in our 
# case it is 12345 but it can be anything
ip=socket.gethostbyname('localhost')
port = 12345	
s.bind(('localhost', port))		 
print ("socket binded to %s" %(port)) 
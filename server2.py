from xmlrpc.server import SimpleXMLRPCServer

def concatenate(str1, str2):
    return str1 + str2

server = SimpleXMLRPCServer(("localhost", 8000))
print("Server running on port 8000...")

server.register_function(concatenate, "concatenate")

server.serve_forever()
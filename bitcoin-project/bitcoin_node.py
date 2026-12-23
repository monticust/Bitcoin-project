import socket
from protocol_model import VersionCommand, Message, VerackCommand

PORT = 8333


class BitcoinNode:
    def __init__(self,host):
        self.host = host
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    
    def connect (self):
        self.sock.connect((self.host, PORT))
        
    
    def disconnect(self):
        self.sock.close()


    def initiate_communication(self):
        command = VersionCommand.from_host(self.host)
        message = Message.from_command(command)
     
        message.send(self.sock)
        responses = Message.receive(self.sock)
        
        command2 = VerackCommand()
        message2 = Message.from_command(command2)
        message2.send(self.sock)


        for response in responses:
            command_object = response.to_command()
            command_object.print()



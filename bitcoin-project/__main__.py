from bitcoin_node import BitcoinNode
from protocol_model import GetAddrCommand, Message
 

HOST = "34.146.117.255"


node: BitcoinNode = BitcoinNode(HOST)
node.connect()
node.initiate_communication()
node.disconnect()



# command = GetAddrCommand ()

# message = Message.from_command(command)

# print(message.to_bytes().hex())












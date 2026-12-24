class User:
    def __init__(self,username,id):
        self.username=username
        self.id=id
        self.chatroom=None
    def join_chat_room(self,chatroom): 
        if self.chatroom==None:
            self.chatroom=chatroom
            print(f"You have joined a {chatroom.room_name}!")
        else:
            print(f"You have already joined the {self.chatroom.room_name}")

    def leave_chat_room(self):
        if self.chatroom==None:
            print("You haven't joined any chatroom!")
        else:
            self.chatroom=None
            print("Left the Chat Room!")
class Message:
    def __init__(self,sender,content):
        self.sender=sender
        self.content=content
        msg=sender+content
class ChatRoom:
    def __init__(self,room_name):
        self.user_collection=[]
        self.messages_collection=[]
        self.room_name=room_name
    def send_message(self):
        self.messages_collection.append(self.msg)
    def join_user(self,user_name):
        user_name=User(self.username,self.id)
        self.user_collection.append(user_name)
        print(f"{user_name} joined {self.room_name}!")
    def leave_user(self,user_name):
        self.user_collection.remove(user_name)
        print(f"{user_name} left the {self.room_name}!")

c1=ChatRoom("A")
c2=ChatRoom("B")
u1=User("Saket",101)
u1.join_chat_room(c1)
u2=User("Saket",101)
u1.join_chat_room(c2)
u1.leave_chat_room()
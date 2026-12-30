class User:
    def __init__(self,username,id):
        # username and id is created when user gives input
        self.username=username
        self.id=id
        # Their is no chatroom created so it is None
        self.chatroom=None
    # In order to join the chatroom
    def join_chat_room(self,chatroom): 
        if self.chatroom==None:
            self.chatroom=chatroom
            print(f"You have joined a {chatroom.room_name}!")
        else:
            print(f"You have already joined the {self.chatroom.room_name}")
    # Leaving the chatroom
    def leave_chat_room(self):
        if self.chatroom==None:
            print("You haven't joined any chatroom!")
        else:
            self.chatroom=None
            print("Left the Chat Room!")

# Message Section
class Message:
    def __init__(self,sender,content):
        self.sender=sender
        self.content=content
        msg=sender+content
class ChatRoom:
    def __init__(self,room_name):
        # list of users in the chatroom
        self.user_collection=[]
        # list of messages in the chatroom
        self.messages_collection=[]
        # room name 
        self.room_name=room_name
    # Sending messages
    def send_message(self,user,message):
        # checking if the user present in the room or not
        if user not in self.user_collection:
            print(f"{user} must join {self.room_name}")
        else:
        # appending the messages to the message_collection
            self.messages_collection.append()
    # Joining the user
    def join_user(self,user):
        # user's name is stored in a user collection list
        self.user_collection.append(user)
        # here the user connects to the memory that was passed by the person
        print(f"{user.username} joined {self.room_name}!")
    def leave_user(self,user):
        # checking whether the user is in the list
        if user in self.user_collection:
            self.user_collection.remove(user)
            # He is present and leaves the room
            print(f"{user.username} left the {self.room_name}!")
        else:
            # He is not present
            print(f"{user.username} is not in {self.room_name}")
c1=ChatRoom("A")
c2=ChatRoom("B")
u1=User("Saket",101)
u1.join_chat_room(c1)
u2=User("Saket",101)
u1.join_chat_room(c2)
u1.leave_chat_room()
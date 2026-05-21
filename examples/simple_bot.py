from pyeitaa import Eitaa

def main():
    bot = Eitaa("YOUR_TOKEN")

    # test get_me
    print("Testing get_me...")
    me = bot.get_me()
    print(me)

    # test send_message
    print("Testing send_message...")
    msg = bot.send_message(
        chat_id="CHAT_ID",
        text="Hello from Pyeitaa!"
    )
    print(msg)

    # test send_file
    print("Testing send_file...")
    file_resp = bot.send_file(
        chat_id="CHAT_ID",
        file_path="examples/test.png"
    )
    print(file_resp)

if __name__ == "__main__":
    main()
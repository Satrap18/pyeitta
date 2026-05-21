from pyeitaa import Eitaa


TOKEN = "YOUR_TOKEN"
CHAT_ID = "CHAT_ID"
TEST_FILE = "examples/test.png"


def test_get_me(bot):
    print("\n[TEST] get_me")
    result = bot.get_me()
    print(result)


def test_send_message(bot):
    print("\n[TEST] send_message - normal")
    result = bot.send_message(
        chat_id=CHAT_ID,
        text="Hello from Pyeitaa SDK"
    )
    print(result)


def test_send_message_empty_text(bot):
    print("\n[TEST] send_message - empty text (should fail)")
    try:
        bot.send_message(chat_id=CHAT_ID, text="")
    except Exception as e:
        print("Expected error:", e)


def test_send_file(bot):
    print("\n[TEST] send_file")
    result = bot.send_file(
        chat_id=CHAT_ID,
        file_path=TEST_FILE,
        caption="Test file upload"
    )
    print(result)


def test_send_file_invalid_path(bot):
    print("\n[TEST] send_file - invalid path (should fail)")
    try:
        bot.send_file(
            chat_id=CHAT_ID,
            file_path="wrong_path.png"
        )
    except Exception as e:
        print("Expected error:", e)


def test_wrong_token():
    print("\n[TEST] wrong token (auth test)")
    try:
        bad_bot = Eitaa("WRONG_TOKEN")
        bad_bot.get_me()
    except Exception as e:
        print("Expected auth error:", e)


def main():
    bot = Eitaa(TOKEN)

    test_get_me(bot)
    test_send_message(bot)
    test_send_message_empty_text(bot)
    test_send_file(bot)
    test_send_file_invalid_path(bot)
    test_wrong_token()


if __name__ == "__main__":
    main()
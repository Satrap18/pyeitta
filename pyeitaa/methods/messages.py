from typing import Optional
from ..utils.paths import resolve_path

class MessageMethods:

    def send_message(self, chat_id: str, text: str, title: str = None, disable_notification: bool = False, reply_to_message_id: int = None, date: int = None, pin: bool = False, viewCountForDelete: int = None, parse_mode: str = None):

        data = {
            "chat_id": chat_id,
            'text': text,
            'title': title,
            'disable_notification': disable_notification,
            'reply_to_message_id': reply_to_message_id,
            'date': date,
            'pin': pin,
            'viewCountForDelete': viewCountForDelete,
            'parse_mode': parse_mode,
        }
        
        data = {k: v for k, v in data.items() if v is not None}
        
        if not text or text.strip() == "":
            raise ValueError("text cannot be empty")
        
        return self._make_request('sendMessage', data=data)

    def send_file(self, chat_id, file_path: str, caption: str = None, date: int = None, pin: bool = False, viewCountForDelete: int = None):
        
        file_path = resolve_path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found:{file_path}")
        data = {
            "chat_id": str(chat_id),
            "caption": caption,
            "date": date,
            "pin": pin,
            "viewCountForDelete": viewCountForDelete
        }
        data = {k: v for k, v in data.items() if v is not None}
        
        with open(file_path, 'rb') as file:
            
            files = {
                'file': file
            }
        
            return self._make_request('sendFile', data=data, files=files)
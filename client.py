import httpx
from typing import Optional, Dict, Any
import logging

BASE_URL_EITAA = 'https://eitaayar.ir/api/{token}/'

log = logging.basicConfig(format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO)

class Eitaa:
    
    def __init__(self, token: str):
        
        self.token = token
        self.base_url = BASE_URL_EITAA.format(token=token)
        self.client = httpx.Client(timeout=30)
        
    def _make_request(self, method: str, data: Optional[Dict] = None, headers: Dict = None, files: Dict = None) -> Dict[str, Any]:
        
        log = logging.info(f"Starting the request with a {method}")
        if files:
            files_httpx = []
            for key, file_obj in files.items():
                files_httpx.append((key, file_obj))
            
            response = self.client.post(
                self.base_url + method, 
                data=data,  
                files=files_httpx, 
                headers=headers
            )
        else:
            response = self.client.post(
                self.base_url + method, 
                json=data, 
                headers=headers
            )
            
        response.raise_for_status()
        response_json = response.json()
        logging.info(f"Response received and is being converted to json")
        return response_json
    
    def get_me(self):
        return self._make_request('getMe')
        
    def send_Message(self, chat_id: str, text: str, title: str = None, disable_notification: bool = False, reply_to_message_id: int = None, date: int = None, pin: bool = False, viewCountForDelete: int = None, parse_mode: str = None):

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
        
        return self._make_request('sendMessage', data=data)

    def send_file(self, chat_id, file_path: str, caption: str = None, date: int = None, pin: bool = False, viewCountForDelete: int = None):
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
            
            file.close()
        
        return self._make_request('sendFile', data=data, files=files)
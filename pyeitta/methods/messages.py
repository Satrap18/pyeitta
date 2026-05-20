from typing import Optional

class MessageMethods:
    
    def send_message(
        self,
        chat_id: str,
        text: str,
        pars_mode: Optional[str] = None
    ):
        data = {
            "chat_id": chat_id,
            "text": text,
            "pars_mode": pars_mode
        }
        
        data = {
            k: v for k, v in data.items()
            if v is not None
        }
        
        return self._request(
            "sendMessage",
            data=data
        )
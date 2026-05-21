from pyeitaa.network.session import HTTPSession
from pyeitaa.methods.messages import MessageMethods
from pyeitaa.methods.users import UserMethods

BASE_URL_EITAA = 'https://eitaayar.ir/api/{token}/'

class Eitaa(HTTPSession,
            MessageMethods,
            UserMethods):
    
    def __init__(self, token: str):
        
        self.token = token
        base_url = BASE_URL_EITAA.format(token=token)
        
        super().__init__(
            base_url=base_url
        )
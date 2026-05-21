import httpx
import logging
from typing import Optional, Dict, Any
from pyeitaa.exceptions import EitaaError, EitaaAPIError, EitaaAuthError, EitaaFileError, EitaaValidationError

log = logging.getLogger(__name__)

class HTTPSession:
    
    def __init__(self, base_url: str):
        
        self.base_url = base_url
        
        self.client = httpx.Client(timeout=30)
            
    def _make_request(self,
                      method: str,
                      data: Optional[Dict] = None,
                      headers: Dict = None,
                      files: Dict = None
                      ) -> Dict[str, Any]:

        log.info(f"Starting the request with a {method}")
        
        try:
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
        except httpx.RequestError as e:
            raise EitaaAPIError(f"Network error: {e}")
        
        response.raise_for_status()
        response_json = response.json()

        if response.status_code == 401:
            raise EitaaAuthError("Invalid token or unauthorized")
        
        if response.status_code >= 400:
            raise EitaaAPIError(f"Api error: {response.text}")
        
        if not response_json.get("ok"):
            raise EitaaAPIError(
                response_json.get("description", "Unkown API error")
            )

        logging.info(f"Response received from {method}")
        return response_json
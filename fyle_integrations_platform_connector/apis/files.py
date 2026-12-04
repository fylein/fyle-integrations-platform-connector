from typing import List
import base64
import requests

from .base import Base

class Files(Base):
    """
    Class for File API
    """

    def get_as_base64(self, url, file_streaming_supported: bool = False):
        response = None
        if file_streaming_supported:
            response = requests.get(url)
        else:
            response = self.connection.download_file_from_platform(url)
        return base64.b64encode(response.content).decode('ascii')

    def bulk_generate_file_urls(self, data: List[dict], file_streaming_supported: bool = False) ->  List[dict]:
        """
        Bulk generate download and upload URLs
        """

        payload = {
            'data': data
        }

        attachments = self.connection.bulk_generate_file_urls(payload=payload, file_streaming_supported=file_streaming_supported)['data']

        for attachment in attachments:
            attachment['download_url'] = self.get_as_base64(attachment['download_url'], file_streaming_supported)
        
        return attachments

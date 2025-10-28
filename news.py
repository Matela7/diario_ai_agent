# ...existing code...
from worldnewsapi import Configuration, ApiClient
from worldnewsapi.api.news_api import NewsApi
from worldnewsapi.rest import ApiException
import os
import pprint
import dotenv

dotenv.load_dotenv()

API_KEY = os.getenv("WORLD_NEWS_API_KEY")
if not API_KEY:
    raise SystemExit("Brak WORLD_NEWS_API_KEY w pliku .env")

configuration = Configuration(host="https://api.worldnewsapi.com")
configuration.api_key['apiKey'] = API_KEY

def search_sources(source_name: str) -> None:
    with ApiClient(configuration) as api_client:
        api_instance = NewsApi(api_client)
        try:
            api_response = api_instance.search_news_sources(source_name)
            print("The response of NewsApi->search_news_sources:\n")
            pprint.pprint(api_response)
        except ApiException as e:
            print("ApiException when calling NewsApi->search_news_sources: %s\n" % e)
        except Exception as e:
            print("Unexpected exception: %s\n" % e)



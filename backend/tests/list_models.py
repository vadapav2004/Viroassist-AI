from google import genai
from app.core.settings import settings

client = genai.Client(api_key=settings.GOOGLE_API_KEY)

pager = client.models.list()

for i, model in enumerate(pager):
    print(model.name)
    if i >= 20:   # only print the first 20
        break

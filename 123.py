from google import genai


client = genai.Client(
    api_key=""
)


response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="健行科大資工系的畢業門檻是什麼？請在30個字內說完。",
)

print(response.text)
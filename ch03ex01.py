"""
{
  "status": "ok",
  "totalResults": 2,
  "articles": [
    {
      "title": "AI 산업 동향",
      "publishedAt": "2025-12-20",
      "content": "AI 기술은 미디어 산업 전반에 변화를 주고 있다."
    },
    {
      "title": "미디어 자동화 사례",
      "publishedAt": "2025-12-21",
      "content": "콘텐츠 생성 자동화가 확산되고 있다."
    }
  ]
}
"""



import json

json_text = """
{
  "title": "AI 산업 동향",
  "views": 1200,
  "tags": ["AI", "미디어", "자동화"]
}
"""

data = json.loads(json_text)
print(data)
print(type(data))

print(data["title"])
print(data["tags"][0])

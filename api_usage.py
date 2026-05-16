import requests
import json

with open("config.json", "r") as file:
    config = json.load(file)

url = config["api_url"]

prueba = {
    "claim": "Hà Nội hỗ trợ tối đa 5 triệu đồng cho người đổi xe máy xăng sang xe điện.",
    
    "evidence": """
    Theo dự thảo do UBND TP.Hà Nội xây dựng, người có xe máy xăng khi chuyển sang xe điện có giá trị từ 10 triệu đồng trở lên sẽ được hỗ trợ tối đa 5 triệu đồng.
    """
}

prueba_response = requests.post(
    url,
    json=prueba
)

print("Respuesta del modelo:")
print(prueba_response.json())
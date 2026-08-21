import requests
import json
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
def get_meal(restaurant_code, menu_type):
    """
    식사 정보를 가져오는 함수

    Args:
    식당 코드 및 메뉴 유형 매핑
        restaurant_codes = [
            {'name': 'MR1', 'code': 'REST000032'},
            {'name': 'DSR', 'code': 'REST000039'},
            {'name': 'SR1', 'code': 'REST000023'}
        ]

        menu_types = [
            {'name': '아침', 'code': 'BREAKFAST'},
            {'name': '점심', 'code': 'LUNCH'},
            {'name': '저녁', 'code': 'DINNER'}
        ]

    Returns:
    - dict or None: 식사 정보 또는 None (API 호출 실패 시)
    """
    base_url = "http://apigw.samsungds.net:8000"
    api_path = f"/api/1/api/lab/today/{restaurant_code}/{menu_type.upper()}"
    token = "YOUR_CREDENTIAL_KEY" # API HUB에서 받은 키를 입력 하세요.
    try:
        url = f"{base_url}{api_path}"
        headers = {
            'accept': '*/*',
            'X-Dep-Ticket': token
        }
        response = requests.get(url, headers=headers, verify=False)
        if response.status_code == 200:
            data = response.json()
            return data
        else:
            print(f"Failed to retrieve data. Status code: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None
def main():
    restaurant_code = 'REST000032'
    menu_type = 'BREAKFAST'
    result = get_meal(restaurant_code, menu_type)
    if result is not None:
        print(json.dumps(result, indent=4, ensure_ascii=False))
if __name__ == "__main__":
    main()

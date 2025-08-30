import requests

def generate_redeem_code():
    url = 'https://api.freefire.com/redeem'
    data = {'amount': 1000}
    response = requests.post(url, json=data)
    if response.status_code == 200:
        return response.json()['code']
    else:
        print(f'Error generating redeem code: {response.status_code}')
        return None

def verify_redeem_code(code):
    url = f'https://api.freefire.com/redeem/{code}'
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()['valid']
    else:
        print(f'Error verifying redeem code: {response.status_code}')
        return False

def main():
    code = generate_redeem_code()
    if code:
        print(f'Generated redeem code: {code}')
        is_valid = verify_redeem_code(code)
        if is_valid:
            print('Redeem code is valid')
        else:
            print('Redeem code is invalid')
    else:
        print('Failed to generate redeem code')

if __name__ == '__main__':
    main()
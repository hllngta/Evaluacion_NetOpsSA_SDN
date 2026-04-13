import json
with open ('myfile.json', 'r') as config_file:
    parsed_config = json.load (config_file)
print("Valor del token:{}".format(parsed_config['access_token']))
print("Expiracion en segundos del token: {} segundos.".format(parsed_config['expires_in']))
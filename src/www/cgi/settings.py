import os

command_prefix = "$"
logo_url = "https://cdn.discordapp.com/attachments/652207549168484352/862020088788942868/ur-bl2.png"
creation_form_url = 'http://planning.unionrolistes.fr'
# calendar_url = 'http://planning.unionrolistes.fr/Calendar' #Pas utilisé pour l'instant
tmp_wh_location = '/usr/local/src/URbot'
# Le CGI tourne nativement sous Apache sur le VPS (pas dans un conteneur), donc
# localhost:3001, le port publié par le service planning-api de Bot_Base (3000
# est déjà pris par le conteneur MillstoneSteam sur ce VPS).
planning_api_base_url = os.environ.get('PLANNING_API_BASE_URL', 'http://localhost:3001')
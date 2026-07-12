#!/opt/virtualenv/URBot/bin/python
import cgi
import cgitb

import requests
import settings
from urpy import utils

cgitb.enable(display=1)  # , logdir="/usr/local/log/cgi")

# UR_Bot © 2020 by "Association Union des Rôlistes & co" is licensed under Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA)
# To view a copy of this license, visit http://creativecommons.org/licenses/by-nc-sa/4.0/
# Ask a derogation at Contact.unionrolistes@gmail.com


def build_event_payload(form: cgi.FieldStorage) -> dict:
    """ Extracts the fields expected by the planning API's POST /events from the form. """
    return {
        'user_id': int(form.getvalue('user_id')),
        'pseudo': form.getvalue('pseudo'),
        'jdr_type': form.getvalue('jdr_type'),
        'jdr_title': form.getvalue('jdr_title'),
        'jdr_date': form.getvalue('jdr_date'),
        'jdr_horaire': form.getvalue('jdr_horaire'),
        'jdr_length': form.getvalue('jdr_length'),
        'jdr_system': form.getvalue('jdr_system') if form.getvalue('jdr_system') else form.getvalue('jdr_system_other'),
        'jdr_pj': int(form.getvalue('jdr_pj')),
        'platform': form.getlist('platform'),
        'jdr_details': form.getvalue('jdr_details'),
        'min_joueurs': int(form.getvalue('minJoueurs')),
        'max_joueurs': int(form.getvalue('maxJoueurs')),
    }


def main():
    form = cgi.FieldStorage()
    payload = build_event_payload(form)

    # L'API planning se charge de l'envoi de l'annonce sur Discord (via le webhook
    # enregistré par $jdr) et de la persistance dans events.xml.
    response = requests.post(f'{settings.planning_api_base_url}/events', json=payload, timeout=10)
    if response.status_code >= 400:
        raise RuntimeError(f"Échec de la création de l'événement : {response.status_code} {response.text}")

    # Redirects to main page
    utils.html_header_relocate(f"{settings.creation_form_url}?error=isPosted")


try:
    main()
except Exception as e:
    print("Content-Type: text/html")
    print()
    utils.html_header_relocate(f"{settings.creation_form_url}?error=envoi")  # Debug : Mettre cette ligne en commentaire pour voir le détail des erreurs
    raise e

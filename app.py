import streamlit as st
import json
import requests

# --- CONFIGURATION DE L'APPLICATION AXO ---
st.set_page_config(
    page_title="AXO - Moteur d'Action Universel", 
    page_icon="⚡", 
    layout="centered"
)

# Style CSS pour donner un look "Tech Premium" à AXO
st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    h1 { color: #ffffff; font-family: 'Inter', sans-serif; font-weight: 800; text-align: center; }
    h3 { color: #9ab2c9; text-align: center; font-weight: 400; }
    .stButton>button { 
        width: 100%; 
        background: linear-gradient(90deg, #ff4b4b 0%, #ff7676 100%); 
        color: white; 
        font-weight: bold; 
        font-size: 18px;
        border-radius: 8px;
        border: none;
        padding: 10px;
        transition: 0.3s;
    }
    .stButton>button:hover { transform: scale(1.02); box-shadow: 0px 4px 15px rgba(255, 75, 75, 0.4); }
    </style>
    """, unsafe_allow_html=True)

# --- INTERFACE UTILISATEUR ---
st.title("⚡ AXO")
st.subheader("Ne cherchez plus. Agissez.")
st.write("")

# Zone de saisie principale
demande = st.text_input(
    "💬 Entrez votre besoin quotidien :", 
    placeholder="Ex: Trouver un job de barman, Écouter le dernier Jul, Réserver un vol Paris-Tokyo..."
)

# --- CONFIGURATION DE L'IA (OPENAI) ---
# Astuce : Tu pourras remplacer cette variable par ta vraie clé OpenAI ("sk-...")
# pour activer la puissance maximale d'AXO sur tout Internet.
API_KEY = "ENTRE_TA_CLE_OPENAI_ICI" 

def moteur_ia_axo(phrase_utilisateur):
    # Si la clé n'est pas configurée, on utilise un moteur de secours intelligent local
    if API_KEY == "ENTRE_TA_CLE_OPENAI_ICI":
        phrase = phrase_utilisateur.lower()
        if "pain" in phrase or "baguette" in phrase or "boulangerie" in phrase:
            return {"categorie": "🥖 Alimentation & Quotidien", "explication": "AXO a localisé les boulangeries partenaires prêtes à vous livrer immédiatement.", "lien": "https://www.deliveroo.fr/fr/boulangerie", "bouton": "🚀 Commander mon pain via Deliveroo"}
        elif "vol" in phrase or "avion" in phrase or "voyage" in phrase or "tokyo" in phrase:
            return {"categorie": "✈️ Voyage & Billetterie", "explication": "AXO a configuré votre itinéraire sur le comparateur mondial pour bloquer le meilleur prix.", "lien": "https://www.skyscanner.fr", "bouton": "📅 Réserver mon vol au meilleur prix"}
        elif "job" in phrase or "travail" in phrase or "barman" in phrase:
            return {"categorie": "💼 Emploi & Carrière", "explication": "AXO a filtré les offres d'emploi correspondantes pour que vous puissiez postuler en un clic.", "lien": "https://www.indeed.com", "bouton": "🔍 Postuler aux offres disponibles"}
        elif "musique" in phrase or "écouter" in phrase or "jul" in phrase:
            return {"categorie": "🎵 Musique & Divertissement", "explication": "AXO lance votre flux audio directement sur la plateforme de streaming.", "lien": "https://open.spotify.com", "bouton": "🎧 Lancer la musique sur Spotify"}
        else:
            return {"categorie": "🛒 Raccourci Action AXO", "explication": f"AXO a préparé l'accès direct pour : '{phrase_utilisateur}'.", "lien": f"https://www.amazon.fr/s?k={phrase_utilisateur.replace(' ', '+')}", "bouton": f"⚡ Exécuter : {phrase_utilisateur}"}

    # Connexion réelle à l'IA si la clé est présente
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    
    consigne = """Tu es le cerveau d'AXO, une application qui transforme les besoins de la vie (travail, musique, courses, administration, voyage) en LIENS DIRECTS d'action.
    Tu dois renvoyer UNIQUEMENT un objet JSON avec ces 4 clés textuelles : 'categorie', 'explication', 'lien', 'bouton'. 
    Trouve toujours le site web réel le plus efficace pour l'action demandée (ex: Spotify, Skyscanner, Indeed, Amazon, Laposte...)."""

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": consigne},
            {"role": "user", "content": phrase_utilisateur}
        ],
        "response_format": { "type": "json_object" }
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        resultat = json.loads(response.json()['choices'][0]['message']['content'])
        return resultat
    except:
        return None

# --- AFFICHAGE DU RÉSULTAT ---
if demande:
    with st.spinner("⚡ AXO connecte vos systèmes..."):
        action_complete = moteur_ia_axo(demande)
        
    if action_complete:
        st.markdown("---")
        st.success(f"**Secteur d'action :** {action_complete['categorie']}")
        st.info(action_complete['explication'])
        # Le bouton d'action universel AXO
        st.link_button(action_complete['bouton'], action_complete['lien'], type="primary")

# Pied de page pro
st.markdown("---")
st.caption("⚡ AXO Global Corporation © 2026 | L'ère de la recherche est terminée. L'ère de l'action commence.")

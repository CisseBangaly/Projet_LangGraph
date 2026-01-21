import chainlit as cl
from main import app, LAST
from langchain_core.messages import HumanMessage
from db import save_message, create_table, get_history

@cl.on_chat_start
def start():
    create_table()  # S'assure que la table existe au démarrage
    # Identification utilisateur (par défaut : "anonymous")
    user_id = str(cl.user_session.id) if hasattr(cl.user_session, 'id') else "anonymous"
    # Chargement de l'historique depuis la base
    db_history = get_history(user_id, limit=20)
    history = []
    for msg in reversed(db_history):
        if msg['is_user']:
            history.append(HumanMessage(content=msg['message']))
        else:
            # On peut utiliser AIMessage si besoin, mais HumanMessage suffit pour le contexte
            history.append(HumanMessage(content=msg['message']))
    cl.user_session.set("history", history)
    cl.Message(
        content="👋 Bonjour ! Posez-moi une question sur n'importe quel sujet, j'utiliserai mes outils IA pour vous répondre.",
        author="Assistant IA"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    # Historique local pour le contexte
    history = cl.user_session.get("history")
    history.append(HumanMessage(content=message.content))

    # Enregistrement du message utilisateur
    user_id = str(message.author) if hasattr(message, 'author') else "anonymous"
    save_message(user_id, message.content, True)

    # Appel du graphe LangGraph
    res = app.invoke({"messages": history})
    # Récupération de la réponse
    answer = res["messages"][LAST].content

    # Enregistrement de la réponse IA
    save_message(user_id, answer, False)

    # Affichage dans l'interface
    await cl.Message(content=answer, author="Assistant IA").send()
    # Mise à jour de l'historique
    cl.user_session.set("history", history)

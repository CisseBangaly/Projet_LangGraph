from dotenv import load_dotenv
from langchain_core.tools import tool
#from langchain_ollama import ChatOllama
from langchain_tavily import TavilySearch
from langchain_cohere.chat_models import ChatCohere

from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_community.vectorstores import FAISS
from langchain_cohere import CohereEmbeddings

load_dotenv()

@tool
def search_in_pdf_report(query: str) -> str:
    """
    Recherche des information dans le memoire qui est a été rediger pour un master obtenu avec brio.
    """
    # 1. Configuration des embeddings (doit correspondre à ceux utilisés lors de l'ingestion)
    embeddings = CohereEmbeddings(model="embed-multilingual-v3.0")
    
    # 2. Chargement de la base FAISS sauvegardée localement
    # allow_dangerous_deserialization est nécessaire pour charger des fichiers .faiss locaux
    try:
        vector_db = FAISS.load_local(
            "data/faiss_index_pdf", 
            embeddings, 
            allow_dangerous_deserialization=True
        )
        
        # 3. Recherche des 3 segments les plus pertinents
        docs = vector_db.similarity_search(query, k=3)
        
        # 4. Formatage du résultat pour le LLM
        context = "\n---\n".join([d.page_content for d in docs])
        return f"Résultats trouvés dans le rapport :\n\n{context}"
    
    except Exception as e:
        return f"Erreur lors de la recherche dans le PDF : {str(e)}"
@tool
def triple(num:float) -> float:
    """
    param num: a number to triple
    returns: the triple of the input number
    """
    return float(num) * 3

tools = [TavilySearch(max_results=1), triple, search_in_pdf_report]
#llm = ChatCohere(model="command-r-plus").bind_tools(tools)
llm = ChatCohere(model="command-r-08-2024", cohere_api_key="WhRpMe1Ft3g0i9CEwXaC810tdb0iQ7trxpaVRO93").bind_tools(tools)
#llm = ChatOllama(model="qwen3:1.7b", temperature=0).bind_tools(tools)

# if __name__ == "__main__":
#         # Simulation d'un appel direct
#     try:
#         print("🔍 Test de l'outil avec une requête de test...")
#         # L'outil s'utilise comme une fonction grâce au décorateur @tool
#         resultat = search_in_pdf_report.invoke({"query": "Donne moi un résumé du mémoire"})
        
#         print("\n--- RÉPONSE DE L'OUTIL ---")
#         print(resultat)
#     except Exception as e:
#         print(f"❌ Erreur lors du test : {e}")
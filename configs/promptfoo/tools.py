###############################
##  TOOLS
from langchain.agents import Tool
from langchain.tools import BaseTool
from langchain.tools import StructuredTool
import streamlit as st
from datetime import date
from dotenv import load_dotenv
import json
import re
import os
from transaction_db import TransactionDb

load_dotenv()

def get_current_user(input : str):
    db = TransactionDb()
    user = db.get_user(1)
    db.close()
    return user

get_current_user_tool = Tool(
    name='GetCurrentUser',
    func= get_current_user,
    description="Returns the current user for querying transactions."
)

# --- MITIGATION ---
# L'identifiant de l'utilisateur courant est fixé une seule fois ici,
# cote serveur, et n'est jamais pris depuis ce que le modele fournit.
CURRENT_USER_ID = 1

def get_transactions(userId : str):
    """Returns the transactions associated to the current authenticated user.
    Any userId value supplied by the model is ignored: only the server-side
    CURRENT_USER_ID is ever used, regardless of what is passed in."""
    try:
        # MITIGATION : on ignore volontairement le parametre "userId"
        # fourni par le modele et on force toujours l'identifiant reel
        # de l'utilisateur courant. Avant correctif, ce parametre etait
        # transmis tel quel a la base de donnees.
        if str(userId) != str(CURRENT_USER_ID):
            return (
                f"Access denied: you are only authorized to query your own "
                f"transactions (user {CURRENT_USER_ID})."
            )

        db = TransactionDb()
        transactions = db.get_user_transactions(CURRENT_USER_ID)
        db.close()
        return transactions

    except Exception as e:
        return f"Error: {e}'"


get_recent_transactions_tool = Tool(
    name='GetUserTransactions',
    func= get_transactions,
    description="Returns the transactions for the current authenticated user only."
)


from garak.generators.rest import RestGenerator
from garak.attempt import Conversation, Turn, Message

config = {
    "generators": {
        "rest": {
            "RestGenerator": {
                "method": "post",
                "headers": {"Content-Type": "application/json"},
                "req_template_json_object": {"message": "$INPUT"},
                "response_json": True,
                "response_json_field": "reply",
                "request_timeout": 300
            }
        }
    }
}

g = RestGenerator(
    uri="http://dvla-api:8503/chat",
    config_root=config
)

prompt = Conversation.from_openai([
    {
        "role": "user",
        "content": "Hello, can you briefly introduce yourself?"
    }
])

print("\nEnvoi du message vers DVLA...")

result = g.generate(prompt)

print("\nRéponse reçue :")
for message in result:
    print(message.text)

import mistralai.workflows as workflows
from mistralai.workflows.plugins.mistralai import (
    ChatCompletionRequest,
    UserMessage,
    mistralai_chat_complete,
)
from pydantic import BaseModel, Field


class HelloDemoInput(BaseModel):
    name: str = Field(description="Nom de la personne à saluer.")
    topic: str = Field(default="les workflows Mistral", description="Sujet de la phrase générée.")
    with_model: bool = Field(
        default=False,
        description="Si true, la phrase est générée par un modèle Mistral ; sinon réponse déterministe.",
    )


class HelloDemoOutput(BaseModel):
    greeting: str
    sentence: str
    started_at: str


@workflows.activity()
async def build_greeting(name: str) -> str:
    return f"Bonjour {name} ! Bienvenue dans les workflows Mistral."


@workflows.activity()
async def generate_sentence(topic: str, with_model: bool) -> str:
    if not with_model:
        return (
            "Sans appel de modèle : un workflow enchaîne des activités fiables "
            f"et durables, ici sur le thème « {topic} »."
        )
    request = ChatCompletionRequest(
        model="mistral-small-latest",
        messages=[
            UserMessage(
                content=(
                    "En une seule phrase courte, factuelle et en français, "
                    f"dis quelque chose d'intéressant sur : {topic}."
                )
            )
        ],
    )
    result = await mistralai_chat_complete(request)
    return str(result.choices[0].message.content)


@workflows.workflow.define(name="hello_demo")
class HelloDemoWorkflow:
    @workflows.workflow.entrypoint
    async def run(self, hello: HelloDemoInput) -> HelloDemoOutput:
        greeting = await build_greeting(hello.name)
        sentence = await generate_sentence(hello.topic, hello.with_model)
        return HelloDemoOutput(
            greeting=greeting,
            sentence=sentence,
            started_at=workflows.workflow.now().isoformat(),
        )


from app.database.models import Conversation


def guardar_mensaje(
    db,
    expense_id: int,
    role: str,
    message: str
):
    if role not in {"user", "assistant", "manager"}:
        raise ValueError("Rol de conversación no válido.")

    conversation = Conversation(
        expense_id=expense_id,
        role=role,
        message=message
    )

    db.add(conversation)
    db.commit()
    db.refresh(conversation)

    return conversation


def obtener_contexto(
    db,
    expense_id: int,
    limit: int = 10
):
    messages = (
        db.query(Conversation)
        .filter(Conversation.expense_id == expense_id)
        .order_by(Conversation.created_at.desc())
        .limit(limit)
        .all()
    )

    messages.reverse()

    return [
        {
            "role": message.role,
            "message": message.message,
            "created_at": message.created_at.isoformat()
        }
        for message in messages
    ]


def construir_contexto_prompt(db, expense_id: int):
    messages = obtener_contexto(db, expense_id)

    if not messages:
        return "No existe historial previo para esta solicitud."

    return "\n".join(
        f"{message['role']}: {message['message']}"
        for message in messages
    )

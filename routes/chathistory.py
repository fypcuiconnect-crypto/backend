import uuid

from fastapi import APIRouter, HTTPException, Query

from dependencies import ChatbotDep, CurrentUserIdDep

router = APIRouter(tags=["chathistory"])


@router.get("/list_chats")
def list_chats(
    chatbot: ChatbotDep,
    user_id: CurrentUserIdDep,
    skip: int = Query(0, ge=0),
    limit: int = Query(30, ge=1, le=100),
):
    try:
        return chatbot.list_chats(user_id, skip=skip, limit=limit)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/get_new_chat")
def create_new_chat(chatbot: ChatbotDep, user_id: CurrentUserIdDep):
    try:
        chat_id = str(uuid.uuid4())
        chatbot.new_chat(chat_id, user_id)
        return {"chat_id": chat_id, "message": "Successfully created new chat.", "user_id": user_id}
    except KeyError:
        raise HTTPException(
            status_code=404,
            detail="Chat ID already exist try again plz...",
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/get_chat/{chat_id}")
def get_chat(
    chat_id: str,
    chatbot: ChatbotDep,
    user_id: CurrentUserIdDep,
    before_index: int | None = Query(
        None,
        description="Load older pairs with indices strictly before this index.",
    ),
    limit: int = Query(20, ge=1, le=100),
):
    try:
        page = chatbot.load_chat_history_page(
            chat_id, user_id, before_index=before_index, limit=limit
        )
        return {
            "chat_id": chat_id,
            "user_id": user_id,
            **page,
        }
    except KeyError:
        raise HTTPException(status_code=404, detail="Chat ID not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/delete_chat/{chat_id}")
def delete_chat(chat_id: str, chatbot: ChatbotDep, user_id: CurrentUserIdDep):
    try:
        chatbot.delete_chat(chat_id, user_id)
        return {"message": f"Chat with ID {chat_id} has been deleted successfully."}
    except KeyError:
        raise HTTPException(status_code=404, detail="Chat ID not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

from django.db.models        import ProtectedError
from rest_framework          import status
from rest_framework.response import Response
from rest_framework.views    import exception_handler

def custom_exception_handler(exc, context):
    if isinstance(exc, ProtectedError):
        return Response(
            {"detail": "Não é possível excluir: existem registros vinculados a este item."},
            status = status.HTTP_400_BAD_REQUEST,
        )
    return exception_handler(exc, context)
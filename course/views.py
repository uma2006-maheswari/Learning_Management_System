from rest_framework.exceptions import ValidationError
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .courseSerializer import CourseSerializer
from user_app.models import User
import jwt
from Learning_Management_System.settings import SECRET_KEY
from user_app.views import is_authenticated

@api_view(['POST'])
@is_authenticated
def create_course(request):
    try:
        role = request.user.role
        if role not in ["ADMIN", "INSTRUCTOR"]:
            raise ValidationError(
                {"role": "Only ADMIN or INSTRUCTOR can create courses"}
            )

        serializer = CourseSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {
                "message": "Course created successfully",
                "data": serializer.data
            },
            status=201
        )

    except ValidationError as e:
        return Response(
            {
                "message": "Validation failed",
                "errors": e.detail
            },
            status=400
        )

    except Exception as e:
        return Response(
            {
                "message": str(e)
            },
            status=500
        )
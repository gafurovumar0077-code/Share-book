from rest_framework import generics
from .serializers import *
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet



class CreateCategory(ModelViewSet):
    serializer_class = CategorySerializer
    queryset = Category.objects.all()



class CreateBooks(generics.ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



class UpdateBookss(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookSerializer
    queryset = Book.objects.all()



class CreateShowShare(APIView):
    def post(self, request):
        serializer = ShareSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=self.request.user)
            return Response(serializer.data, status=status.HTTP_100_CONTINUE)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    def get(self, request):
        share = Share.objects.all()
        serializer = ShareSerializer(share, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



class UpdateDeleteShare(APIView):
    def get(self, request, pk):
        share = Share.objects.filter(id=pk).first()
        if not share:
            return Response({"error":"review not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ShareSerializer(share)
        return Response(serializer.data, status=status.HTTP_200_OK)
    def put(self, request, pk):
        share = Share.objects.all()
        if not share:
            return Response({"error":"shares not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ShareSerializer(share, data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_200_OK)
    def delete(self, requst, pk):
        share = Share.objects.filter(id=pk).first()
        if not share:
            return Response({"message":"shares not found"}, status=status.HTTP_404_NOT_FOUND)
        share.delete()
        return Response({"message":"share deleted successfully"}, status=status.HTTP_200_OK)



def urls():
    print("""
urlpatterns = [
    path("category/", include(router.urls), name="Create_category"),
    path("create_book/", CreateBooks.as_view(), name="create book"),
    path("update_book/<int:pk>", UpdateBookss.as_view(), name="Update book"),
    path("create_share/", CreateShowShare.as_view(), name="CreateShowShare"),
    path("update_share/<int:pk>", UpdateDeleteShare.as_view(), name="UpdateDeleteShare")
]  
"""
)
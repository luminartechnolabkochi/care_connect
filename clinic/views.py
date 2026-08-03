from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response
# Create your views here.

from clinic.models import Doctor

from clinic.serializers import DocterSerializer

class DocterListCreateView(APIView):

    def get(self,request):

        qs = Doctor.objects.all()

        serializer_instance = DocterSerializer(qs,many=True)

        return Response(data=serializer_instance.data)

    def post(self,request):

        form_data = request.data

        serilaizer_instance = DocterSerializer(data=form_data)#

        if serilaizer_instance.is_valid():

            serilaizer_instance.save()#create() or update()

            return Response(data=serilaizer_instance.data)
        
        else:

            return Response(data=serilaizer_instance.errors)
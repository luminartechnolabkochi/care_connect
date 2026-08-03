from rest_framework import serializers


# rest_farmework>serializers.py>ModelSerializer
# fields are automatically populated
#set of default validations are available
#implimentation of create and update available
from clinic.models import Doctor


class DocterSerializer(serializers.ModelSerializer):

    class Meta:

        model = Doctor
        
        fields = "__all__"
        # fields = ["id","name","specialization","experience","hospital","consultation_fee","available"]

        read_only_fields =["id"] 





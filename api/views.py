import json
import re
from django.http import JsonResponse
from rest_framework import routers, serializers, viewsets
from rest_framework.response import Response
from rest_framework.exceptions import NotFound
from api.models import *
from .serializers import AtharSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.pagination import PageNumberPagination
# Create your views here.

def remove_tashkeel(text):
    return re.sub(r'[\u064b-\u0652]', '', text)


def bookToDB(file_path, book_name, category):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        book = Book.objects.filter(name=book_name).first()
        # person = Person.objects.filter(name="مجاهد بن جبر").first()
        i = 1
        for item in data:
            athar_without_tashkeel = remove_tashkeel(item['text'])
            athar = Athar(book=book, num=i, athar=athar_without_tashkeel, mainCategory=category)
            athar.save()
            i += 1

    except Exception as e:
        print(e)



# bookToDB(file_path =full_path, book_name=file_name_without_ext)

# import os

# folder_path = r"M:\الكتب\التزكية"  
# i = 1
# for filename in os.listdir(folder_path):
#     full_path = os.path.join(folder_path, filename)
    
#     if os.path.isfile(full_path):  
#         file_name_without_ext = os.path.splitext(filename)[0]
#         # book = Book(name= file_name_without_ext, en_name="{i}", category="tzkia")
#         # book.save()
#         # i +=1
#         # bookToDB(file_path =full_path, book_name=file_name_without_ext, category="tzkia")
        
# # Athar.objects.filter().delete()




 

class APIListView(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get(self, request, *args, **kwargs):

        api_urls = {
            "hadith": {
                "الموطأ": "http://127.0.0.1:8000/api-v1/hadith/mutaa/",
                "سنن أبي داود": "http://127.0.0.1:8000/api-v1/hadith/sunan_abi_dawod/",
                "سنن ابن ماجه": "http://127.0.0.1:8000/api-v1/hadith/sunan_ibn_majah/",
                "سنن الترمذي": "http://127.0.0.1:8000/api-v1/hadith/sunan_eltermezy/",
                "سنن النسائي": "http://127.0.0.1:8000/api-v1/hadith/sunan_elnasaey/",
                "صحيح ابن خزيمة": "http://127.0.0.1:8000/api-v1/hadith/sahih_ibn_khozayma/",      
                "صحيح البخاري": "http://127.0.0.1:8000/api-v1/hadith/sahih_bukhari/",
                "صحيح مسلم": "http://127.0.0.1:8000/api-v1/hadith/sahih_muslim/",
                "مسند أحمد": "http://127.0.0.1:8000/api-v1/hadith/musnad_ahmad/",
                "مسند إسحاق بن راهويه": "http://127.0.0.1:8000/api-v1/hadith/musnad_ishaq/",      
                "مسند الدارمي": "http://127.0.0.1:8000/api-v1/hadith/musnad_darimi/",
                "مصنف ابن أبي شيبة": "http://127.0.0.1:8000/api-v1/hadith/musannaf_ibn_abi_shayba/",
                "مصنف عبد الرزاق الصنعاني": "http://127.0.0.1:8000/api-v1/hadith/musannaf_abd_alrazzak/"
            },
            "fiqh": {
                "الأوسط": "http://127.0.0.1:8000/api-v1/fiqh/al_awst/",
                "الإشراف": "http://127.0.0.1:8000/api-v1/fiqh/al_ishraf/",
                "المغني": "http://127.0.0.1:8000/api-v1/fiqh/al_mughni/",
                "الموطأ": "http://127.0.0.1:8000/api-v1/fiqh/mutaa/",
                "مسائل الإمام أحمد رواية ابنه": "http://127.0.0.1:8000/api-v1/fiqh/masael_ahmad_ibnuh/"
            },
            "tafser": {
                "تفسير مجاهد": "http://127.0.0.1:8000/api-v1/tafser/tafsir_mujahid/",
                "تفسير ابن أبي حاتم": "http://127.0.0.1:8000/api-v1/tafser/tafsir_ibn_abi_hatim/",    "تفسير الطبري": "http://127.0.0.1:8000/api-v1/tafser/tafsir_tabari/",
                "تفسير عبد الرزاق": "http://127.0.0.1:8000/api-v1/tafser/tafsir_abd_alrazzak/"    
            },
            "akida": {
                "الأثار العقدية الواردة عن الخلفاء الراشدين الأربعة": "http://127.0.0.1:8000/api-v1/akida/aqidah_khulafa/",
                "الأثار العقدية الواردة عن عمر بن عبد العزيز": "http://127.0.0.1:8000/api-v1/akida/aqidah_omar/",
                "الأثار الواردة بكتب ابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/akida/athar_ibn_abi_dunya/",
                "الأثار الواردة في كتب مسائل الإمام أحمد": "http://127.0.0.1:8000/api-v1/akida/athar_masael_ahmad/",
                "الإبانة الكبرى": "http://127.0.0.1:8000/api-v1/akida/al_ibana_alkubra/",
                "الإيمان لابن أبي شيبة": "http://127.0.0.1:8000/api-v1/akida/iman_ibn_abi_shayba/",
                "الرد على الجهمية للدارمي": "http://127.0.0.1:8000/api-v1/akida/radd_aljahmiya/", 
                "السنة لحرب الكرماني": "http://127.0.0.1:8000/api-v1/akida/sunnah_harb/",
                "السنة لعبد الله بن أحمد": "http://127.0.0.1:8000/api-v1/akida/sunnah_abdullah_ibn_ahmad/",
                "السنة للخلال": "http://127.0.0.1:8000/api-v1/akida/sunnah_khallal/",
                "الشرح والإبانة على أصول السنة والديانة": "http://127.0.0.1:8000/api-v1/akida/sharh_wa_ibana/",
                "الشريعة للأجري": "http://127.0.0.1:8000/api-v1/akida/al_sharia_ajurry/",
                "شرح أصول اعتقاد أهل السنة والجماعة": "http://127.0.0.1:8000/api-v1/akida/sharh_usul_i3tiqad/"
            },
            "tzkia": {
                "إصلاح المال لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/islah_almal/", 
                "اصطناع المعروف لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/istina3_alma3ruf/",
                "الأمر بالمعروف والنهي عن المنكر لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/amr_bilmaruf_nahi_anil_munkar/",
                "الأهوال لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/al_ahwal/",        
                "الأولياء لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/al_awliya/",      
                "الإخلاص والنية لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/ikhlas_wa_niya/",
                "الإخوان لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/ikhwan/",
                "الاعتبار وأعقاب السرور لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/al_3itibar/",
                "التواضع والخمول لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/tawaduc_wa_khumul/",
                "التوبة لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/tawba/",
                "التوكل على الله لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/tawakul/", 
                "الجوع لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/al_ju3/",
                "الحلم لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/al_helm/",
                "الرضا عن الله بقضائه": "http://127.0.0.1:8000/api-v1/tzkia/rida_qadaa/",
                "الرقة والبكاء لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/riqqa_wa_buka/",
                "الزهد لأبي داود": "http://127.0.0.1:8000/api-v1/tzkia/zuhd_abi_dawud/",
                "الزهد لأحمد بن حنبل": "http://127.0.0.1:8000/api-v1/tzkia/zuhd_ahmad/",
                "الزهد لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/zuhd_ibn_abi_dunya/",    "الزهد والرقائق لابن المبارك": "http://127.0.0.1:8000/api-v1/tzkia/zuhd_wa_raqaeq/",
                "الشكر لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/shukr/",
                "الصبر والثواب عليه": "http://127.0.0.1:8000/api-v1/tzkia/sabr_wa_thawab/",       
                "الصمت لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/samt/",
                "العزلة والانفراد لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/uzla_wa_infiraad/",
                "العقل وفضله لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/3aql_wa_fadluh/",
                "العقوبات لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/uqubat/",
                "العمر والشيب لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/3umr_wa_shayb/",
                "الفرج بعد الشدة لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/faraj_baad_shidda/",
                "القبور لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/quboor/",
                "القناعة والتعفف لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/qana3a_wa_ta3affuf/",
                "المتمنين لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/mutamannin/",     
                "المرض والكفارات لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/marad_wa_kafarat/",
                "المطر والرعد والبرق لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/matar_racd_barq/",
                "المنامات لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/manamat/",        
                "النفقة على العيال لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/nafaqa_3ala_ayal/",
                "الهم والحزن لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/hamm_wa_huzn/",    "الوجل والتوثق بالعمل لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/wajal_wa_tawthuq/",
                "الورع لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/waraa/",
                "اليقين لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/yaqin/",
                "حسن الظن بالله لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/husn_al_dhann_billah/",
                "حلم معاوية لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/hulm_muawiyah/",    "ذم الغيبة والنميمة لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/dham_al_gheeba_wa_namima/",
                "ذم الكذب لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/dham_al_kadhib/", 
                "ذم الملاهي لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/dham_al_malahy/",
                "صفة الجنة لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/sifat_al_janna/",    "صفة النار لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/sifat_al_nar/",  
                "فضائل رمضان لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/fadael_ramadan/",
                "قصر الأمل لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/qasr_al_amal/",  
                "مجابو الدعوة لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/mujabu_al_dawwa/",
                "محاسبة النفس لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/muhasabat_al_nafs/",
                "مدارة الناس لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/mudarat_al_nas/",
                "مكائد الشيطان لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/makaed_al_shaytan/",
                "مكارم الأخلاق لابن أبي الدنيا ابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/makarim_al_akhlaq/",
                "من عاش بعد الموت لابن أبي الدنيا": "http://127.0.0.1:8000/api-v1/tzkia/man_aasha_baad_almawt/"
            }
            }

        return Response(api_urls, status=status.HTTP_200_OK)




@api_view(['GET'])
def get_athar_book(request, book, **kwargs):
    quary = Athar.objects.filter(book__en_name =book)
    paginator = PageNumberPagination()
    paginator.page_size = 10 
    athar = paginator.paginate_queryset(quary, request)
    serializer = AtharSerializer(athar, many=True)
    return paginator.get_paginated_response(serializer.data)
    
    
    
@api_view(['GET'])
def get_athar_by_num(request, book, num, **kwargs):
    athar = Athar.objects.filter(book__en_name =book, num=num).first()
    serializer = AtharSerializer(athar, many=False)
    if athar:
        return Response(serializer.data, status= status.HTTP_200_OK)
    else:
        return Response(serializer.data, status= status.HTTP_404_NOT_FOUND)
from django.db import models

# Create your models here.
CAT_CHOICES = {
    "akida": "العقيدة",
    "fiqh": "الفقه",
    "hadith": "الحديث",
    "tafser": "التفسير",
    "tzkia": "التزكية",
}

class Book(models.Model):
    name = models.CharField(verbose_name="اسم الكتاب", max_length=100)
    en_name = models.CharField(verbose_name="الاسم بالانجليزية", max_length=100)
    category = models.CharField(choices=CAT_CHOICES , max_length=20)
    
    def __str__(self):
        return self.name

class Person(models.Model):
    name = models.CharField(verbose_name="الاسم", max_length=100)
    bio = models.CharField(null=True, blank=True, verbose_name="نبذة عنه")
    
    def __str__(self):
        return self.name


class Athar(models.Model):
    book = models.ForeignKey(Book, verbose_name=("الكتاب"), on_delete=models.CASCADE, related_name="athar")
    num = models.PositiveIntegerField(verbose_name="رقم الأثر")
    athar = models.CharField(verbose_name="الأثر")
    person = models.ForeignKey(Person, verbose_name=("القائل"), on_delete=models.CASCADE, related_name="athar",null=True, blank=True)
    mainCategory = models.CharField(verbose_name="التصنيف العام", choices=CAT_CHOICES , max_length=50)
    branchCategory = models.CharField(verbose_name="التصنيف الفرعي", max_length=50, null=True, blank=True)

    def __str__(self):
        return f"أثر {self.num} - كتاب {self.book}"



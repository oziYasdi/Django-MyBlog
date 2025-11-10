from django.db import models
from django.utils import timezone
class Post(models.Model): #db'de post isminde tablo oluşturduk 
    title=models.CharField(max_length=100) # db'deki ilk sütunumuz 
    content=models.TextField()
    date_posted=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title



class Comment(models.Model): #kullanıcıların yrum yapabilmesi için gerekli tablo 
    post=models.ForeignKey(Post, on_delete=models.CASCADE,related_name='comments')
    name=models.CharField(max_length=100) #yorum yapan kişinin adı 
    email=models.EmailField()
    body=models.TextField() #yorum kısmı 
    date_added=models.DateTimeField(default=timezone.now) #Elle değiştirilebilir, esnek tarih
    def __str__(self):
        return f'Comment by {self.name}' # yorumu kim yaptıysa ismi gözüksün diye böyle yazdık.




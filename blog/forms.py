from django import forms
from .models import Post,Comment 

class PostForm(forms.ModelForm):
    class Meta:
        model=Post
        fields= ['title' , 'content']
#model = Post → Bu formun bağlı olduğu veritabanı modeli Post.
#fields = ['title', 'content'] → Kullanıcıya sadece bu iki alanı göster.
#Yani bu form, “bir blog gönderisi oluştur” formudur.
#Kullanıcı başlık (title) ve içerik (content) girer. Django bu formdan gelen veriyi doğrudan Post tablosuna kaydedebilir.

class CommentForm(forms.ModelForm):
    class Meta:
        model=Comment
        fields= ['name' , 'email', 'body']


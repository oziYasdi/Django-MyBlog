from django.shortcuts import render,get_object_or_404,redirect
from .models import Post,Comment 
from .forms import PostForm,CommentForm

def home(request): # bir sayfadan diğer sayfaya giderken istek atarız o yüzden request yazdık. 
    posts=Post.objects.all() #Bu satır veritabanındaki tüm blog gönderilerini çeker.
    return render (request , 'blog/home.html' , {'posts':posts})

def post_detail(request,id):# kullanıcı post detay sayfasına gidince o postla alakalı veriiler çıkacak.
    #id → hangi blog gönderisinin detay sayfasının gösterileceğini belirtir (URL’den gelir)

    post=get_object_or_404(Post,id=id)# Post modelinde id eşleşen gönderiyi arar. Bulamazsa otomatik 404 sayfası döner.
    #Bu, kullanıcı yanlış bir ID girerse hata vermek yerine güzel bir sayfa göstermek için kullanılır.
    
    comments=post.comments.all() #bu postla alakalı yapılan tüm yorumları gösterecek

    if request.method=="POST": #Kullanıcı yorum formunu gönderdiğinde HTTP isteği POST olur. Bu blok, form verilerini işlemek için çalışır
        comment_form=CommentForm(request.POST) #request.POST → formdan gelen tüm verileri içerir. CommentForm → forms.py'de tanımladığımız ModelForm.

        if comment_form.is_valid(): #form verileri kurallara uygun mu kontrol eder (örneğin boş bırakılmamalı, e-posta geçerli olmalı vs.)
            new_comment=comment_form.save(commit=False)#veritabanına kaydetmeden önce formdan bir nesne oluşturur.
            new_comment.post=post #bu yorumu ilgili gönderiye bağlar
            new_comment.save() # veritabanıa kaydeder

            return redirect('post_detail' , id=post.id) #Yorum eklendikten sonra kullanıcıyı aynı gönderi detay sayfasına geri yönlendirir. 
            #Bu sayede sayfayı yeniler ve tekrar formu boş olarak gösterir.
        
    else:#Eğer GET isteği ise (sayfa açılışı)
        comment_form=CommentForm() #Yani kullanıcı sayfayı ilk açtığında boş bir yorum formu gösterilir.

    return render(request , 'blog/post_detail.html', {'posts':post , 'comments':comments , 'comment_form': comment_form})        


#yeni bir blog gönderisi oluşturmak için
def post_new(request): #request → tarayıcıdan gelen HTTP isteğini taşır.
    if request.method=="POST": #Kullanıcı formu doldurup gönderdiğinde HTTP isteği POST olur. 
        form=PostForm(request.POST) #request.POST → formdan gelen verileri içerir. PostForm → model tabanlı form, otomatik doğrulama ve veritabanına kaydetme özelliği var.
        if form.is_valid(): #form verileri kurallara uygun mu kontrol eder
            form.save() # uygunsa form'u Post modeline kaydeder.
            return redirect('home') #redirect('home') → kullanıcıyı ana sayfaya yönlendirir (yeni gönderi kaydedildikten sonra)

    else: #Kullanıcı sayfayı açtıysa boş bir form gösterilir. Yani “Yeni gönderi oluştur” formu ekranda görüntülenir.
        form=PostForm()
    return render(request, 'blog/post_edit.html' , {'form': form})       


#mevcut bir blog gönderisini düzenlemek için kullanılan view
def post_edit(request, id):
    
    #Post modelinden, URL’de verilen id ile eşleşen gönderiyi alır. bbulamazsa 404 hata mesajı verir.
    post=get_object_or_404(Post, id=id)

    if request.method == "POST":# Kullanıcı formu doldurup kaydetmeye çalıştığında HTTP isteği POST olur. Bu blok, form verilerini işlemek ve kaydetmek için çalışır.
        form=PostForm(request.POST, instance=post) #request.POST → formdan gelen veriler. instance=post → formun düzenlenecek mevcut gönderi ile ilişkili olduğunu söylüyo
        #Böylece form var olan verileri günceller, yeni kayıt oluşturmaz.

        if form.is_valid(): #form verileri kurallara uygun mu kontrol eder
            form.save() # uygunsa form'u Post modeline kaydeder.
            return redirect('post_detail', id=post.id)  #kullanıcıyı güncellenmiş gönderinin detay sayfasına yönlendirir

    else : #Kullanıcı sayfayı ilk açtığında, form mevcut verilerle dolu olarak gösterilir.
        form = PostForm(instance=post) #bir değişiklik yapılmadıysa
    return render(request, 'blog/post_edit.html',{'form': form} ) 




def post_delete(request, id):
    post=get_object_or_404(Post, id=id)
    post.delete()
    return redirect('home')
        

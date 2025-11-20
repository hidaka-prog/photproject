from django.shortcuts import render
from django.views.generic import TemplateView, ListView, CreateView
from django.urls import reverse_lazy
from .forms import PhotoPostForm
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .models import PhotoPost
from django.views.generic import DetailView 
from django.views.generic import DeleteView
from django.views.generic import FormView
from .forms import ContactForm
from django.contrib import messages
from django.core.mail import EmailMessage

class IndexView(ListView):
    template_name = 'index.html'
    queryset = PhotoPost.objects.order_by('-posted_at')  # ←新しい順に
    paginate_by = 3


@method_decorator(login_required, name='dispatch')
class CreatePhotoView(CreateView):
    form_class = PhotoPostForm
    template_name = "post_photo.html"
    success_url = reverse_lazy('photo:post_done')

    def form_valid(self, form):
        postdata = form.save(commit=False)
        postdata.user = self.request.user
        postdata.save()
        return super().form_valid(form)


class PostSuccessView(TemplateView):
    template_name = 'post_success.html'


class CategoryView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):
        category_id = self.kwargs['category']
        return PhotoPost.objects.filter(
            category=category_id
        ).order_by('-posted_at')


class UserView(ListView):
    template_name = 'index.html'
    paginate_by = 3

    def get_queryset(self):
        user_id = self.kwargs['user_id']  # ← URLのパラメータ名と合わせる！
        return PhotoPost.objects.filter(
            user__id=user_id  # ← 外部キー参照は user__id にする
        ).order_by('-posted_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user_id = self.kwargs['user_id']
        context['view_user'] = PhotoPost.objects.filter(user__id=user_id).first().user
        return context


class DetailView(DetailView):
    
    template_name = 'detail.html'
    model = PhotoPost




class MypageView(ListView):

    template_name='mypage.html'
    #
    paginate_by = 3
    #
    def get_queryset(self):
        #
        queryset = PhotoPost.objects.filter(
            user=self.request.user).order_by('-posted_at')
        #
        return queryset
    

class PhotoDeleteView(DeleteView):
    '''
    '''
    #
    model = PhotoPost
    #
    template_name= 'photo_delete.html'
    #
    success_url=reverse_lazy('photo:mypage')

    def delete(self, request, *args, **kwargs):
        '''
        '''
        #
        return super().delete(request, *args, **kwargs)
    


class ContactView(FormView):
    template_name ='contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('photo:contact')

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['title']
        message_text = form.cleaned_data['message']   # ←ここを修正！

        subject = 'お問い合わせ: {}'.format(title)

        body = (
            '送信者名: {0}\nメールアドレス: {1}\nタイトル: {2}\nメッセージ:\n{3}'
            .format(name, email, title, message_text)
        )

        from_email = 'kmm2559307@stu.o-hara.ac.jp'
        to_list = ['kmm2559307@stu.o-hara.ac.jp']

        email_message = EmailMessage(
            subject=subject,
            body=body,
            from_email=from_email,
            to=to_list,
        )
        email_message.send()

        # ここで本物の messages.success を使用できる
        messages.success(
            self.request,
            'お問い合わせは正常に送信されました。'
        )

        return super().form_valid(form)

from django.shortcuts import render,redirect
from django.views.generic import View
from .forms import CakeForm
from .models import Cake
from django.http import HttpResponse

class CakeAddView(View):
    template_name='cake_add.html'
    form_class=CakeForm
    def get(self,request,*args,**kwargs):
        form_instance=self.form_class()
        return render(request,self.template_name,{'form':form_instance})
    def post(self,request,*args,**kwargs):
        form_data=request.POST
        form_instance=self.form_class(form_data,files=request.FILES)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            Cake.objects.create(**data)
            return redirect("cake-list")
        return render(request,self.template_name)
    
class CakeListView(View):
    template_name="cake_list.html"
    def get(self,request,*args,**kwargs):
        qs=Cake.objects.all()
        return render(request,self.template_name,{'data':qs})
    
class CakeDetailView(View):
    template_name="cake_detail.html"
    def get(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        qs=Cake.objects.get(id=id)
        return render(request,self.template_name,{'data':qs})
    
class CakeDeleteView(View):
    def get(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        Cake.objects.get(id=id).delete()
        return redirect("cake-list")

class CakeUpdateView(View):
    template_name="cake_update.html"
    form_class=CakeForm
    def get(self,request,*args,**kwargs):
        id=kwargs.get("pk")
        cake_object=Cake.objects.get(id=id)
        form_instance=self.form_class(instance=cake_object)
        return render(request,self.template_name,{'form':form_instance})
    def post(self,request,*args,**kwargs):
        id=kwargs.get('pk')
        cake_object=Cake.objects.get(id=id)
        form_data=request.POST
        form_instance=self.form_class(form_data,instance=cake_object,files=request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect("cake-list")
        return render(request,self.template_name,{'form':form_instance})


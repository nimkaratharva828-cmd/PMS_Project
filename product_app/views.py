from django.shortcuts import render,redirect
from product_app.models import *

# Create your views here.
def home_view(request):
    return render(request,"product_app/index.html")

def get_All_Products(request):
    db = Product.objects.all()
    context = {"data":db}

    return render(request,"product_app/display.html",context)

def insert_product(request):

    if request.method == "POST":
        r=request.POST.get("prodid")
        name=request.POST.get("prodnm")
        cat=request.POST.get("prodcat")
        pr=request.POST.get("prodprice")
        quan=request.POST.get("prodquan")

        obj = Product(pid=r,p_name=name,category=cat,price=pr,quantity=quan)
        obj.save()

        return redirect("/display/")  #return redirect("www.youtube.com")



    return render(request,"product_app/add.html")
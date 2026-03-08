from itertools import product

from django.contrib.auth import authenticate,logout
from django.shortcuts import render,redirect,HttpResponse
from ecom.models import Category,Product,UserCreateFrom,Order,Contactus,Brand
from django.contrib.auth.decorators import login_required
from cart.cart import Cart
from django.contrib.auth.models import User




def index(request):
    cat=Category.objects.all()
    brand=Brand.objects.all()
    brandId=request.GET.get('brand')
    catId=request.GET.get("category")
    if catId:
        pro=Product.objects.filter(sub_category=catId)
    elif brandId:
        pro=Product.objects.filter(brand=brandId)
    else:
        pro=Product.objects.all()
    param={"category":cat,"product":pro,'brand':brand}
    return render(request,'index.html',param)

def signup(request):
    if request.method=='POST':
        form=UserCreateFrom(request.POST)
        if form.is_valid():
            new_user=form.save()
            new_user=authenticate(
                username=form.cleaned_data['username'],
                pasqsword=form.cleaned_data['password1']
            )
            return redirect('index')

    else:
        form=UserCreateFrom()

    context={
        'form':form
    }
    return render(request,'registration/signup.html',context)

def logouts(request):
    logout(request)
    return redirect('index')


@login_required(login_url="/accounts/login/")
def cart_add(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.add(product=product)
    return redirect("index")


@login_required(login_url="/accounts/login/")
def item_clear(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.remove(product)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def item_increment(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.add(product=product)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def item_decrement(request, id):
    cart = Cart(request)
    product = Product.objects.get(id=id)
    cart.decrement(product=product)
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def cart_clear(request):
    cart = Cart(request)
    cart.clear()
    return redirect("cart_detail")


@login_required(login_url="/accounts/login/")
def cart_detail(request):
    return render(request, 'cart/cart_detail.html')

def checkout(request):
    if request.method=='POST':
        address=request.POST.get("address")
        phone=request.POST.get("phone")
        pincode=request.POST.get("pincode")
        cart=request.session.get('cart')
        uid=request.session.get('_auth_user_id')
        user=User.objects.get(pk=uid)
        #print(cart)
        #print(user)
        for i in cart:
            #print(i)
            a=int(cart[i]['price'])
            b=int(cart[i]['quantity'])
            total=a*b
            order=Order(
                user=user,
                product=cart[i]['name'],
                price=cart[i]['price'],
                quantity=cart[i]['quantity'],
                image=cart[i]['image'],
                address=address,
                phone=phone,
                pincode=pincode,
                total=total
            )
            order.save()
        request.session['cart']={}  #after placing order cart should be empty
        return HttpResponse("<h1>Order is Placed....</h1>")

def your_order(request):
    uid = request.session.get('_auth_user_id')
    user = User.objects.get(pk=uid)
    order=Order.objects.filter(user=user)
    context={
        "order":order
    }
    return render(request,"order.html",context)

def contact(request):
    if request.method=='POST':
        name=request.POST.get("name")
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        data=Contactus(name=name,email=email,subject=subject,message=message)
        data.save()
        context={
            "msg":"Your request is submited we will connect shortly..!!!"
        }
        return render(request, 'contactus.html',context)
    return render(request,'contactus.html')

def product_page(request):
    cat = Category.objects.all()
    brand = Brand.objects.all()
    brandId = request.GET.get('brand')
    catId = request.GET.get("category")
    if catId:
        pro = Product.objects.filter(sub_category=catId)
    elif brandId:
        pro = Product.objects.filter(brand=brandId)
    else:
        pro = Product.objects.all()
    param = {"category": cat, "product": pro, 'brand': brand}
    return render(request,'product.html',param)

def product_detail(request,id):
    cat = Category.objects.all()
    brand = Brand.objects.all()
    brandId = request.GET.get('brand')
    #catId = request.GET.get("category")
    if id:
        pro = Product.objects.filter(id=id).first()
    elif brandId:
        pro = Product.objects.filter(brand=brandId)
    else:
        pro = Product.objects.all()
    param = {"category": cat, "product": pro, 'brand': brand}
    return render(request,'product_detail.html',param)


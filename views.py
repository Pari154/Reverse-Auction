from django.shortcuts import render,redirect
from django.db.models import Q,F
from datetime import date
from . models import CatMst, SubCatMst,UserMst,SellerMst,StateTbl,CityTbl,BankTbl,ItemTbl,BiddingTbl,PaymentTbl,WinnerTbl,DeliveryTbl,CoinTblTrans
from . forms import CatForm, SubCatForm,UserForm,SellerForm,StateForm,CityForm,BankForm,ItemForm,BiddingForm,PaymentForm,WinnerForm,DeliveryForm,ItemFormUpate,SellerUpdateForm,CoinTransForm
from django.template import loader
from django.http import HttpResponse
from django.http import HttpResponseRedirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate
from django.db.models import Count, Min

def IndexView(request):
    return render(request,"Index.html")
def ContactUs(request):
    return render(request, "ContactUs.html")

def CatTrans(request):
    form=CatForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request, 'Admin/CatForm.html',{'form':form})

def SubCatTrans(request):
    form=SubCatForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request, 'Admin/SubCatForm.html',{'form':form})
def UserTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=UserForm()
        else:
          cid = UserMst.objects.get(pk=id)
          form=UserForm(instance=cid)
        return render(request,'UserForm.html',{'form':form})
    else:
        if(id==0):
            form=UserForm(request.POST, request.FILES)
        else:
            cid=UserMst.objects.get(pk=id)
            form=UserForm(request.POST, request.FILES, instance=cid)
        if form.is_valid():
            form.save()
        return redirect('UserTrans')
    return render(request, 'UserForm.html',{'form':form})
def UserList(request):
    UserSession =request.session.get('User')
    context={'UserList': UserMst.objects.filter(Username=UserSession)}
    return render(request,'CLient/UserList.html',context)
def fpw(request):
    return render(request,'fpw.html')
def forgotpassword(request):
    Username=request.POST['Username']
    Email=request.POST['Emailid']
    
    #UserType=request.POST['Emp']
    #if(UserType=="Emp"):
    if UserMst.objects.filter(Q(username=Username)& Q(emailid=Email)).exists():
        member=UserMst.objects.get(username=Username)
        pw=member.password
        mydata="Your Password is"+pw
        context={'msg':mydata}
        return render(request,'fpw.html',context)
    else:
        mydata="Invalid Username or email"
        context={'msg':mydata}
        return render(request,'fpw.html',context)
'''
def cpw(request):
    return render(request, "ChangePassword.html")
'''
def ChangePassword(request):
    if(request.method=="POST"):
        Username=request.POST['Username']
        Opw=request.POST['oldpassword']
        Npw=request.POST['newpassword']
        Cpw=request.POST['confirmpassword']
        if(Npw==Cpw):
           if(UserMst.objects.filter(Q(username=Username)& Q(password=Opw)).exists()):
               member = UserMst.objects.get(username=Username)
               member.password=Npw
               member.save()
               msg="Update Successfully"
               context={"msg":msg}
               return render(request,'Client/ChangePassword.html', context)
           else:
               msg="Invalid Information"
               context={"msg":msg}
               return render(request,'Client/ChangePassword.html',context)
        else:
            msg="New and Confirmpassword Not Matched"
            cpntext={"msg":msg}
            return render(request,'Client/ChangePassword.html',context)
    else:
        return render(request,'Client/ChangePassword.html')
           
    return render(request,'Client/ChangePassword.html')
def Login(request):
    flag=0
    if(request.method=='POST' and flag==0):
        Username=request.POST['Username']
        password=request.POST['password']
        UserType = request.POST['User']
        if(Username=='Admin' and password=='Admin' and UserType=='Admin'):
            request.session['Admin'] = Username
            flag=1
            return redirect('Admindashboard')
        elif(flag==0 and UserType=='User'and (UserMst.objects.filter(Q(Username=Username)&Q(Password=password)).exists())):
            request.session['User']=Username 
            flag=1
            return redirect('Clientdashboard')
        elif(flag==0 and UserType=='Seller'and (SellerMst.objects.filter(Q(Username=Username)&Q(Password=password)&Q(Status=True)).exists())):
            request.session['Seller']=Username 
            flag=1
            return redirect('Sellerdashboard')
    
        else:
            form=AuthenticationForm()
            return render(request,'Login.html',{'form':form})
    else:
        form=AuthenticationForm()
        return render(request,'Login.html',{'form':form})
    

    
def Logout(request):
    if 'Admin' in request.session:
             del request.session['Admin']
             return redirect("Login")
    if 'User' in request.session:
             del request.session['User']
             return redirect("Login")
    
def SellerTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=SellerForm()
        else:
          cid = SellerMst.objects.get(pk=id)
          form=SellerForm(instance=cid)
    else:
        if(id==0):
            form=SellerForm(request.POST, request.FILES)
        else:
            cid=SellerMst.objects.get(pk=id)
            form=SellerForm(request.POST, request.FILES, instance=cid)
        if form.is_valid():
            form.save()
        return redirect('SellerTrans')
    return render(request, 'SellerForm.html',{'form':form})

def SellerList(request):
    SellerSession = request.session.get('Seller')
    context={'SellerList': SellerMst.objects.filter(Username=SellerSession)}
    return render(request,'Seller/SellerList.html',context)
def ItemSellerList (request):
    context={'ItemList': ItemTbl.objects.filter(Status = False)}
    return render(request,'Seller/ItemSellerList.html',context)

    

def ChangePassword(request):
    if(request.method=="POST"):
        Username=request.POST['Username']
        Opw=request.POST['oldpassword']
        Npw=request.POST['newpassword']
        Cpw=request.POST['confirmpassword']
        if(Npw==Cpw):
           if(SellerMst.objects.filter(Q(username=Username)& Q(password=Opw)).exists()):
               member = SellerMst.objects.get(username=Username)
               member.password=Npw
               member.save()
               msg="Update Successfully"
               context={"msg":msg}
               return render(request,'Seller/ChangePassword.html', context)
           else:
               msg="Invalid Information"
               context={"msg":msg}
               return render(request,'Seller/ChangePassword.html',context)
        else:
            msg="New and Confirmpassword Not Matched"
            cpntext={"msg":msg}
            return render(request,'Seller/ChangePassword.html',context)
    else:
        return render(request,'Seller/ChangePassword.html')
           
    return render(request,'Seller/ChangePassword.html')
def Admindashboard(request):
    return render(request,"Admin/index.html")
def Clientdashboard(request):
    return render(request,"Client/index.html")
def Sellerdashboard(request):
    return render(request,"Seller/index.html")
def StateTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=StateForm()
        else:
          cid = StateTbl.objects.get(pk=id)
          form=StateForm(instance=cid)
        return render(request,"Admin/StateForm.html",{'form':form})
    else:
        if(id==0):
            form=StateForm(request.POST)
        else:
            cid=StateTbl.objects.get(pk=id)
            form=StateForm(request.POST,instance=cid)
        if form.is_valid():
            form.save()
        return redirect('StateTrans')
def StateList(request):
    context={'StateList': StateTbl.objects.filter(Status=False)}
    return render(request,'Admin/StateList.html',context)



def CityTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=CityForm()
        else:
          cid = CityTbl.objects.get(pk=id)
          form=CityForm(instance=cid)
        return render(request,"Admin/CityForm.html",{'form':form})
    else:
        if(id==0):
            form=CityForm(request.POST)
        else:
            cid=CityTbl.objects.get(pk=id)
            form=CityForm(request.POST,instance=cid)
        if form.is_valid():
            form.save()
        return redirect('CityTrans')
def CityList(request):
    context={'CityList': CityTbl.objects.all()}
    return render(request,'Admin/CityList.html',context)


def BankTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=BankForm()
        else:
          cid = BankTbl.objects.get(pk=id)
          form=BankForm(instance=cid)
        return render(request,"Admin/Bankform.html",{'form':form})
    else:
        if(id==0):
            form=BankForm(request.POST)
        else:
            cid=BankTbl.objects.get(pk=id)
            form=BankForm(request.POST,request.FILES,instance=cid)
    if form.is_valid():
        form.save()
        return redirect('BankTrans')
def BankList(request):
    context={'BankList': BankTbl.objects.all()}
    return render(request,'Admin/BankList.html',context)
def WinnerTrans(request):
    form=WinnerForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/WinnerForm.html',{'form':form})

def DeliveryTrans(request):
    form=DeliveryForm(request.POST)
    if(form.is_valid()):
        form.save()
    return render(request,'Admin/DeliveryForm.html',{'form':form})


def ItemTrans(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=ItemForm()
        else:
          cid = ItemTbl.objects.get(pk=id)
          form=ItemForm(instance=cid)
        return render(request,"Seller/ItemForm.html",{'form':form})
    else:
        if(id==0):
            form=ItemForm(request.POST,request.FILES)
        else:
            cid=ItemTbl.objects.get(pk=id)
            form=ItemForm(request.POST, request.FILES, instance=cid)
        if form.is_valid():
            form.save()
        return redirect('ItemTrans')
def ItemList(request):
    SellerSession = request.session.get('Seller')
    if(SellerMst.objects.filter(Q(Username=SellerSession)).exists()):
        member = SellerMst.objects.get(Username=SellerSession)
        sellerid = member.SellerId
        context={'ItemList': ItemTbl.objects.filter(SellerId_id=sellerid)}
        return render(request,'Seller/ItemList.html',context)
def ItemAdminList (request):
    context={'ItemList': ItemTbl.objects.filter(Status = False)}
    return render(request,'Admin/ItemAdminList.html',context)


 




# def CoinTrans(request,):
#     form=CoinForm(request.POST)
#     if(form.is_valid()):
#         form.save()
#         return redirect('CoinTrans')
#     return render(request,'Client/CoinForm.html',{'form':form})
    
  
def ItemTransUpdate(request,id=0):
    if request.method=="GET":
        if(id==0):
            form=ItemFormUpate()
        else:
          cid = ItemTbl.objects.get(pk=id)
          form=ItemFormUpate(instance=cid)
        return render(request,"Admin/ItemForm.html",{'form':form})
    else:
        if(id==0):
            form=ItemFormUpate(request.POST,request.FILES)
        else:
            cid=ItemTbl.objects.get(pk=id)
            form=ItemFormUpate(request.POST, request.FILES, instance=cid)
        if form.is_valid():
            form.save()
        return redirect('ItemAdminList')

def SellerApproveList(request):
    context={'SellerList': SellerMst.objects.filter(Status=False)}
    return render(request,'Admin/SellerApproveList.html',context)
	

def SellerTransUpdate(request,id=0):
    if request.method=="GET":
        if (id==0):
            form = SellerUpdateForm()
        else:
            Uid = SellerMst.objects.get(pk=id)
            form = SellerUpdateForm(instance=Uid)
        return render(request,"Admin/SellerForm.html", {'form': form}) 
    else:
        if (id==0):
            form= SellerUpdateForm(request.POST, request.FILES)
        else:
            Uid = SellerMst.objects.get(pk=id)
            form = SellerUpdateForm(request.POST, request.FILES, instance=Uid)
        if form.is_valid():
            form.save()
        return redirect('SellerApproveList')
    

def OutsideViewList(request):
     context={'ItemList': ItemTbl.objects.filter(Status=True, EndDate__gte=date.today())}
     return render(request,'ViewList.html',context)
def ClientViewList(request):
     context={'ItemList': ItemTbl.objects.filter(Status=True, EndDate__gte=date.today())}
     return render(request,'Client/ViewList.html',context)

def AddCoins(request):
    if request.method == "POST":
        form = CoinTransForm(request.POST)
        if form.is_valid():
            coin = form.save(commit=False)

            coin.BuyerId = request.session.get('User')  # ✅ SET HERE
            coin.Date  =  date.today()
            coin.save()
            if(UserMst.objects.filter(Q(Username=coin.BuyerId)).exists()):
                member = UserMst.objects.get(Username=coin.BuyerId)
                member.TotalCoin = member.TotalCoin + coin.TotalCoin

                member.save()
            return redirect('AddCoins')
    else:
        form = CoinTransForm()

    return render(request, 'Client/AddCoins.html', {'form': form})
def PaymentTrans(request):
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            pform = form.save(commit=False)

            pform.PaymentDate  =  date.today()
            pform.BuyerName = request.session.get('User')  # ✅ SET HERE
            pform.save()

            return redirect('PaymentTrans')
        
    else:
        form = PaymentForm()

    return render(request, 'Client/PaymentForm.html', {'form': form})

def StateDelete(request, id):
    state = StateTbl.objects.get(pk=id)
    state.Status = False   
    state.save()
    return redirect('StateList')

def BiddingTranss(request):
    if(request.method=="POST"):
        itemid = request.POST.get('ItemId')
        buyername = request.session.get('User')
        bdate = request.POST.get('TDate')
        coin = request.POST.get('Coin')
        pendingcoin= request.POST.get("PendingCoin")
        if(int(coin)-int(pendingcoin) <0):

            BiddingTbl.objects.create(ItemName=itemid, BuyerName=buyername, Date=bdate, BidCoin=coin)
 
            if(UserMst.objects.filter(Q(Username=buyername)).exists()):
                
                member = UserMst.objects.get(Username=buyername)
                pendingcoin=member.TotalCoin
                member.TotalCoin = member.TotalCoin - int(coin) 
                member.save()
        else:
            msg="Insufficient Coin"
            context={"msg": msg, 'ItemId': itemid, 'TDate': bdate, 'PendingCoin': pendingcoin}
            return render(request,'Client/BiddingForm.html',context)


    return redirect(ClientViewList)  


def BiddingTrans(request):
    ItemId  = request.GET.get('id', '') 
    today =  date.today() 
    buyername = request.session.get('User')
    if(UserMst.objects.filter(Q(Username=buyername)).exists()):
                
        member = UserMst.objects.get(Username=buyername)
        pendingcoin=member.TotalCoin
    context = {
        'ItemId': ItemId,'TDate':today.strftime('%Y-%m-%d'),'PendingCoin':pendingcoin
    }

    form = BiddingForm(initial={'ItemId':ItemId, 'TDate':today})
    context['form'] = form
    if(request.POST):
        form = BiddingForm(request.POST)
        if(form.is_valid()):
            form.save()
    return render(request, 'Client/BiddingForm.html', context)

def ViewItemList(request):
    context={'ItemList': ItemTbl.objects.filter(Status=True, EndDate__lte=date.today())}
    return render(request,'EndedViewList.html',context)
def AdminViewList(request):
    context = {'ItemList': ItemTbl.objects.filter(Status=True, EndDate__lte=date.today()).exclude(ItemId__in=WinnerTbl.objects.values_list('ItemId_id', flat=True))}
    return render(request,'Admin/AdminViewList.html',context)
def WinnerTrans(request):
    item_id = request.GET.get('id', '')
    today = date.today()
    BuyerName = ''
    BidCoin = ''
    item = None

    if item_id:
        item = ItemTbl.objects.filter(pk=item_id).first()
        item_name = item.ItemName if item else ''
        unique_bids = BiddingTbl.objects.filter(ItemName=item_name).values('BidCoin').annotate(count=Count('*')).filter(count=1)
        if unique_bids.exists():
            min_bid = unique_bids.aggregate(min_bid=Min('BidCoin'))['min_bid']
            winner = BiddingTbl.objects.filter(ItemName=item_name, BidCoin=min_bid).first()
            if winner:
                BidCoin = winner.BidCoin
                BuyerName = winner.BuyerName

    if not BuyerName:
        context = {
            'ItemId': item_id,
            'ItemName': item.ItemName if item else '',
            'error': 'No winner could be determined for this item.',
            'Date': today,
        }
        form = WinnerForm(initial={'ItemId': item_id, 'WinDate': today})
        context['form'] = form
        return render(request, 'Admin/WinnerForm.html', context)

    context = {
        'ItemId': item_id,
        'ItemName': item.ItemName if item else '',
        'BuyerName': BuyerName,
        'BidCoin': BidCoin,
        'Date': today,
    }

    form = WinnerForm(initial={'ItemId': item_id, 'BuyerId': UserMst.objects.filter(Username=BuyerName).values_list('BuyerId', flat=True).first(), 'BidCoin': BidCoin, 'WinDate': today})
    context['form'] = form
    if request.method == 'POST':
        form = WinnerForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request, 'Admin/WinnerForm.html', context)
def WinnerTranss(request):
    if request.method == "POST":
        ItemId = request.POST.get('ItemId')
        BuyerName = request.POST.get('User')
        Date = request.POST.get('TDate')
        Coin = request.POST.get('Coin ')
        buyer = UserMst.objects.filter(Username=BuyerName).first()
        if buyer and ItemId:
            WinnerTbl.objects.create(ItemId_id=ItemId, BuyerId=buyer, BidCoin=Coin, WinDate=Date)
            return redirect('AdminViewList')
    return redirect('WinnerTrans')


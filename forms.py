from django import forms
from . models import CatMst,SubCatMst,UserMst,SellerMst,StateTbl,CityTbl,BankTbl,ItemTbl,BiddingTbl,PaymentTbl,WinnerTbl,DeliveryTbl,CoinTblTrans

class CatForm(forms.ModelForm):
    class Meta:
        model = CatMst
        fields ='__all__'

class SubCatForm(forms.ModelForm):
    class Meta:
        model = SubCatMst
        fields ='__all__'
    
    def __init__(self, *args, **kwargs):
        super(SubCatForm, self).__init__(*args, **kwargs)
        self.fields['CategoryId'].empty_label='---Select Category----'

class UserForm(forms.ModelForm):
    Password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = UserMst
        fields ='__all__'

class SellerForm(forms.ModelForm):
    Password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = SellerMst
        fields = ('SellerId','SellerName','CompanyName','Description','Email','Username','Password','Phone','Address','CityId','StateId','Img')
        lables = {'SellerId':'Seller','SellerName': 'SellerName','CompanyName':'Company name','Description':'Description','Email':'email','Username':'Username','Password':'Password','Phone':'phone','Address':'Address','CityId':'CityId','StateId':'Stateid','img':'img'}

class SellerUpdateForm(forms.ModelForm):
    Password=forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = SellerMst
        fields = ('SellerId','SellerName','CompanyName','Description','Email','Username','Password','Phone','Address','Status','CityId','StateId','Img')
        lables = {'SellerId':'Seller','SellerName': 'SellerName','CompanyName':'Company name','Description':'Description','Email':'email','Username':'Username','Password':'Password','Phone':'phone','Address':'Address','Status':'Status','CityId':'CityId','StateId':'Stateid','img':'img'}

    def __init__(self, *args, **kwargs):
        super(SellerUpdateForm, self).__init__(*args, **kwargs)
        self.fields['CityId'].empty_label='---Select City----'
        self.fields['StateId'].empty_label='---Select Category----'

class StateForm(forms.ModelForm):
    class Meta:
        model = StateTbl
        fields = ('StateName',)
        lables = {'StateName':'StateName'}

class CityForm(forms.ModelForm):
    class Meta:
        model = CityTbl
        fields ='__all__'
 
    def __init__(self, *args, **kwargs):
        super(CityForm, self).__init__(*args, **kwargs)
        self.fields['StateId'].empty_label='---Select Category----'
      



class ItemForm(forms.ModelForm):
    class Meta:
        model = ItemTbl
        fields = ('ItemName','ItemId','CategoryId','SubCategoryId','SellerId','Img','Price','Duration')
        lables = {'ItemName': 'Item Name','ItemId':'Item Id','Categoryid': 'CategoryId','SubCategoryId': 'SubCategoryId','SellerId':'SellerId','Img': 'Img','Price':'Price','Duration': 'Duration'}
 

class ItemFormUpate(forms.ModelForm):
    class Meta:
        model = ItemTbl
        fields = ('ItemName','ItemId','CategoryId','SubCategoryId','SellerId','Img','Price','Duration','Status','StartDate','EndDate')
        lables = {'ItemName': 'Item Name','ItemId':'Item Id','Categoryid': 'CategoryId','SubCategoryId': 'SubCategoryId','SellerId':'SellerId','Img': 'Img','Price':'Price','Duration': 'Duration','Status':'Status','StartDate':'StartDate','EndDate':'EndDate'}
        widgets = {
            'StartDate':forms.DateInput(attrs={'type':'date'}),
            'EndDate':forms.DateInput(attrs={'type':'date'}),

        }


        


class WinnerForm(forms.ModelForm):
    class Meta:
        model = WinnerTbl
        fields ='__all__'

class DeliveryForm(forms.ModelForm):
    class Meta:
        model = DeliveryTbl
        fields ='__all__'

# class CoinForm(forms.ModelForm):
#     class Meta:
#         model = CoinTbl
#         fields = {'BuyerId',}
#         lables = {'BuyerId': 'Buyerid'}
class CoinTransForm(forms.ModelForm):
    class Meta:
        model = CoinTblTrans
        fields = {'TotalCoin',}
        lables = {'TotalCoin': 'totalCoin'}
class BankForm(forms.ModelForm):
    class Meta:
        model = BankTbl
        fields = '__all__'

class BiddingForm(forms.ModelForm):
    class Meta:
        model = BiddingTbl
        fields = ('ItemName','BuyerName')
        labels = {'ItemName' : 'Item Name','BuyerName' : 'Buyer Name'}
 
class PaymentForm(forms.ModelForm):
    class Meta:
        model = PaymentTbl
        fields = ('Amount', 'BankName', 'TransactionId')
        labels = {'Amount' : 'Amount', 'BankName' : 'Bank Name', 'TransactionId' : 'Transaction Id'}

    def __init__(self, *args, **kwargs):
        super(PaymentForm, self).__init__(*args, **kwargs)
        self.fields['BankName'].empty_label = '----Select Bank----'  






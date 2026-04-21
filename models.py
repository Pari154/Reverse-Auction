from django.db import models
from datetime import date

class CatMst(models.Model):
    CategoryId = models.AutoField(primary_key=True)
    CategoryName = models.CharField(max_length=30, unique=True)
    Status = models.CharField(max_length=10)

    def __str__(self):
        return self.CategoryName
    
class SubCatMst(models.Model):
    SubCategoryId = models.AutoField(primary_key=True)
    SubCategoryName = models.CharField(max_length=30, unique=True)
    CategoryId = models.ForeignKey(CatMst,on_delete=models.CASCADE)
    Status = models.CharField(max_length=10)

    def __str__(self):
        return self.SubCategoryName

class StateTbl(models.Model):
    StateId = models.AutoField(primary_key=True)
    StateName = models.CharField(max_length=30, unique=True)
    Status = models.BooleanField(default=True)

    def __str__(self):
        return self.StateName

class CityTbl(models.Model):
    CityId = models.AutoField(primary_key=True)
    CityName = models.CharField(max_length=30, unique=True)
    StateId = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    Status = models.CharField(max_length=10)

    def __str__(self):
        return self.CityName

class SellerMst(models.Model):
    SellerId = models.AutoField(primary_key=True)
    SellerName = models.CharField(max_length=50)
    CompanyName = models.CharField(max_length=50)
    Description = models.CharField(max_length=100, blank=True)
    Email = models.CharField(max_length=50, unique=True)
    Username = models.CharField(max_length=30, unique=True)
    Password = models.CharField(max_length=30)
    Phone = models.CharField(max_length=15, unique=True)
    Address = models.CharField(max_length=100)
    StateId = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    CityId = models.ForeignKey(CityTbl, on_delete=models.CASCADE)
    Img = models.ImageField()
    
    Status = models.BooleanField(default=False)

    def __str__(self):
        return self.SellerName  

class UserMst(models.Model):
    BuyerId = models.AutoField(primary_key=True)
    BuyerName = models.CharField(max_length=50)
    Email = models.CharField(max_length=50, unique=True)
    Username = models.CharField(max_length=30, unique=True)
    Password = models.CharField(max_length=30)
    Phone = models.CharField(max_length=15, unique=True)
    Img = models.ImageField()
    TotalCoin = models.IntegerField(default=10)
    IsActivated = models.CharField(max_length=10, default="False")

    def __str__(self):
        return self.BuyerName



class BankTbl1(models.Model):
    BankId = models.AutoField(primary_key=True)
    BankName = models.CharField(max_length=50)

    def __str__(self):
        return self.BankName



class BankTbl(models.Model):
    BankId = models.AutoField(primary_key=True)
    BankName = models.CharField(max_length=50)

    def __str__(self):
        return self.BankName

class ItemTbl(models.Model):
    ItemId = models.AutoField(primary_key=True)
    ItemName = models.CharField(max_length=30)
    CategoryId = models.ForeignKey(CatMst, on_delete=models.CASCADE)
    SubCategoryId = models.ForeignKey(SubCatMst, on_delete=models.CASCADE)
    SellerId = models.ForeignKey(SellerMst, on_delete=models.CASCADE)
    Img = models.ImageField()
    Price = models.IntegerField()
    Duration = models.IntegerField()
    Status = models.BooleanField(default=False)
    StartDate=models.DateField(null=True,blank=True)
    EndDate=models.DateField(null=True,blank=True)
    def __str__(self):
        return self.ItemName
'''        
    def __str__(self) -> str:
        return self.StartDate.strftime('%d/%m/%Y')
    def __str__(self) -> str:
        return self.EndDate.strftime('%d/%m/%Y')
'''    
    

class BiddingTbl(models.Model):
    BidId = models.AutoField(primary_key=True)
    ItemName = models.CharField(max_length=30)
    BuyerName = models.CharField(max_length=30)
    BidCoin = models.IntegerField()
    Date = models.DateField()

    def __str__(self):
        return str(self.BidId)
    
class PaymentTbl(models.Model):
    PaymentId = models.AutoField(primary_key=True)
    PaymentDate = models.DateField()
    BuyerName = models.CharField(max_length=30)
    Amount = models.IntegerField()
    BankName = models.ForeignKey(BankTbl, on_delete=models.CASCADE)
    TransactionId = models.CharField(max_length=50)

    def __str__(self):
        return self.PaymentId

    

    
 
 

    
class DeliveryTbl(models.Model):
    DeliveryId = models.AutoField(primary_key=True)
    ItemId = models.ForeignKey(ItemTbl, on_delete=models.CASCADE)
    WinnerId = models.ForeignKey('WinnerTbl', on_delete=models.CASCADE)
    Address = models.CharField(max_length=30)
    State = models.ForeignKey(StateTbl, on_delete=models.CASCADE)
    City = models.ForeignKey(CityTbl, on_delete=models.CASCADE)
    Date = models.DateField()

    def __str__(self):
        return str(self.DeliveryId)
    
# class CoinTbl(models.Model):
#     CoinId = models.AutoField(primary_key=True)
#     BuyerId = models.ForeignKey(UserMst, on_delete=models.CASCADE)
#     TotalCoin = models.IntegerField(default=10)
#     Date = models.DateField(default=date.today)


#     def __str__(self):
#         return str(self.CoinId)
class CoinTblTrans(models.Model):
    CoinId = models.AutoField(primary_key=True)
    BuyerId = models.CharField(max_length=20)
    TotalCoin = models.IntegerField()
    Date = models.DateField()


    def __str__(self):
        return str(self.CoinId)

class WinnerTbl(models.Model):
    WinnerId = models.AutoField(primary_key=True)
    ItemId = models.ForeignKey(ItemTbl, on_delete=models.CASCADE)
    BuyerId = models.ForeignKey(UserMst, on_delete=models.CASCADE)
    BidCoin = models.IntegerField()
    WinDate = models.DateField()

    def __str__(self):
        return str(self.WinnerId)
    
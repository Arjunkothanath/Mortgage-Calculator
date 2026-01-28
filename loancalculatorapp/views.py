from django.shortcuts import render
from.models import *

# Create your views here.
def index(request):
    if request.method == 'POST':
        amount=request.POST.get('amount')
        year=request.POST.get('year')
        rate=request.POST.get('rate')
        calculator.objects.create(amount=amount,year=year,rate=rate)
        if type == 'repayment':
            n=year*1
            r=rate/(12*100)
            emi = (amount*r*(1-r)**n)/(((1+r)**n)-1)



    return render(request,'index.html',{'emi'=emi})
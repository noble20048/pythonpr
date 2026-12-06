credit_score = int(input('Enter the credit score :  '))
downpayment = 0
if credit_score == 0:
    print("No credit score. Property can't be provided using downpayment")
elif credit_score < 1000:
    downpayment = 1000000 / 10
    print(f"You have low credit score. Downpayment: {downpayment}")
elif credit_score > 1000:
    downpayment = 1000000 / 20
    print(f"you have high credit score. Downpayment: {downpayment}")
else:
    print("calculation ended")

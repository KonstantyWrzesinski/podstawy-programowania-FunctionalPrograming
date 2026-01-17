stock=[(20,5.50),(15,8.30),(37,3.85),(4,11.60)]
print('Products in stock: ',stock)
print('Total value: ',sum(list(map(lambda x:x[0]*x[1],stock))))
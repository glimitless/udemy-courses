'''
Assignment 1
'''

wallet_value = 50

item_cost = 15
sales_tax_percent = 0.03
item_total_cost = item_cost + (item_cost * sales_tax_percent) 

wallet_value = wallet_value - item_total_cost

print(f'After purchasing the item, you have {wallet_value} left in your wallet')

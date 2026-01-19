import pandas as pd

# Define the data for each tab
home_data = {
    'Welcome_Title': ['Amoria Bliss'],
    'Subtext': ['Handcrafted Luxury for Your Soul'],
    'Hero_Image_URL': ['https://images.unsplash.com/photo-1603006375271-7f3b904bb150']
}

occasions_data = {
    'Occasion_Name': ['Diwali', 'Birthdays'],
    'Image_URL': ['https://images.unsplash.com/photo-1511795409834-ef04bbd61622', 'https://images.unsplash.com/photo-1530103862676-fa8c9d34bd3b'],
    'Description': ['Celebrate the festival of lights.', 'Make their day glow.']
}

builder_data = {
    'Category': ['Basket', 'Basket', 'Candle', 'Candle', 'Goodie', 'Goodie'],
    'Item_Name': ['Luxury Box', 'Wooden Tray', 'Rose Soy', 'Oud Wood', 'Chocolate', 'Silk Wrap'],
    'Price': [500, 300, 450, 600, 150, 50],
    'Image_URL': ['https://via.placeholder.com/300']*6
}

contact_data = {
    'Email': ['hello@amoriabliss.com'],
    'Phone': ['+91 1234567890'],
    'Address': ['Mumbai, India'],
    'About_Us_Text': ['We create pure soy wax candles for elegant spaces.']
}

# Save to Excel
with pd.ExcelWriter('data.xlsx') as writer:
    pd.DataFrame(home_data).to_excel(writer, sheet_name='Home', index=False)
    pd.DataFrame(occasions_data).to_excel(writer, sheet_name='Occasions', index=False)
    pd.DataFrame(builder_data).to_excel(writer, sheet_name='Hamper_Builder', index=False)
    pd.DataFrame(contact_data).to_excel(writer, sheet_name='Contact_us', index=False)

print("data.xlsx created successfully!")
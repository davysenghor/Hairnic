import os

phone_placeholder = '221771251256'
phone_real = '221708353504'

phone_display_placeholder = '+221 77 125 12 56'
phone_display_real = '+221 70 835 35 04'

for filename in ['index.html', 'product.html', 'contact.html']:
    filepath = os.path.join(r'c:\Users\EMIR\Desktop\Hairnic', filename)
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace(phone_placeholder, phone_real)
        content = content.replace(phone_display_placeholder, phone_display_real)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Updated {filename}')

print('All updates successful!')

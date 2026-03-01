

def make_shirt(size: str , text: str):
    if size.upper() in ['XXS','XS','S','M','L','XL','XXL','XXXL']:
        print(f'T-shirt is {size.upper()}, and the text on it will be: "{text}" ')
    else:
        print('You enter the size incorrectly!')
make_shirt('m','Amanbek')
make_shirt(size=  'l',text= 'CODIFY')
make_shirt('w','ERROR')
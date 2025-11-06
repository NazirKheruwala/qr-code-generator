import qrcode

website_link = 'https://youtu.be/SeJdMvVNULA?si=IojskrWnobS-xTL_'

qr = qrcode.QRCode(version = 1, box_size = 5, border = 5)

qr.add_data(website_link)

qr.make()

img = qr.make_image(back_color = 'white', fill_color = 'black')

img.save('new_image.png')
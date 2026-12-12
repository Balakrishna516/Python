#Building a QRCODE Scanner using Python

import pyqrcode
import png

#give your link for which qrcode to be created
link="https://www.github.com/in/https://github.com/Balakrishna516/"
qr=pyqrcode.create(link)
print(qr)
qr.png("myqr.png",scale=25)

import qrcode

print("Oskar Teodorovych, IT-32")

text = "Oskar Teodorovych, IT-32, oskar.teodorovych@example.com"
image = qrcode.make(text)
image.save("contact.png")
print("saved: contact.png")

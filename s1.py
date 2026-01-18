ss=684500
ngay=ss//86400
gio=(ss-ngay*86400)//3600
phut=(ss-ngay*86400-gio*3600)//60
giay=ss-ngay*86400-gio*3600-phut*60
print(ngay,gio,phut,giay)

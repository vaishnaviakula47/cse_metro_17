#*title metro ticket booking
#source station
#destination
#no of tickets
#book button*
import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
from gtts import gTTS
import base64
#Qr code generating
def generate_qr(data):
    qr=qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img=qr.make_image(fill_color="black",back_color="white")
    return img
#sreamlint ui
st.set_page_config(page_title="Metro Ticket Booking",page_icon=" ")
st.title("Metro Ticket Booking System With QR code+Auto Voice")
stations=["Ameerpet","Miyapur","LB Nagar","KPHB","JNTU"]
Name=st.text_input("passenger name")
source=st.selectbox("source station",stations)
destination=st.selectbox("destination station",stations)
no_of_tickets=st.number_input("number of tickets",min_value=1,value=1)
price_per_ticket=30
total_amount=no_of_tickets*price_per_ticket
st.info(f"total amount:${total_amount}")
#booking button
if st.button("book ticket"):
    if Name.strip()=="":
        st.error("please enter passenger name!!")
    elif source == destination:
        st.error("source and destination cannot be same")
    else:
        #generate booking id
        booking_id=str(uuid.uuid4())[:8]
        #QR CODE GENERATION
        qr_data=(f"BookingID:{booking_id}\n"
                f"Name: {Name}\nFrom: {source}\nTo: {destination}\n Tickets: {no_of_tickets}"
                 )
        qr_img=generate_qr(qr_data)
        buf=BytesIO()
        qr_img.save(buf, format="PNG")
        qr_bytes=buf.getvalue()
        st.success("Ticket Booked Successfully!")
        st.write("### Ticket details")
        st.write(f"Booking ID:{booking_id}")
        st.write(f"Passenger:{Name}")
        st.write(f"from:{source}")
        st.write(f"To:{destination}")
        st.write(f"Tickets:{no_of_tickets}")
        st.write(f"Amount Paid:${total_amount}")
        st.image(qr_bytes,width=250)
                     
                     
        
        

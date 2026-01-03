import streamlit as st

st.title("Çevrim Hesaplayıcı")
st.write("Kullanıcıların aldıkları bonuslara göre spor, casino ve slot/diğer oyunlar çevrimlerini hesaplar.")

st.divider()

bonus_secim = st.selectbox(
    "Kullanıcı hangi bonusu aldı?",
    ["Seçiniz", "A) %5 Yatırım Bonusu", "B) %15 Yatırım Bonusu", "C) Doğum Günü Bonusu", "D) Aylık Vip Kayıp", "E) Haftalık Kayıp"]
)

secim = bonus_secim[0] if bonus_secim != "Seçiniz" else None

if secim == "A":
    st.subheader("A) %5 Yatırım Bonusu")
    yatirim = st.number_input("Yatırım tutarını girin:", min_value=0.0, step=1.0)
    
    if yatirim > 0:
        bonus = yatirim * 0.05
        toplam = yatirim + bonus
        spor_cevrim = toplam * 1
        sdlot_cevrim = toplam * 1
        casino_cevrim = toplam * 1
        
        st.info(f"Bonus: {bonus:.2f} ₺ | Toplam: {toplam:.2f} ₺")
        
        ysporcevrim = st.number_input("Spor alanında ne kadar çevrim yaptınız?", min_value=0.0, step=1.0)
        ycasinocevrim = st.number_input("Casino alanında ne kadar çevrim yaptınız?", min_value=0.0, step=1.0)
        ysdcevrim = st.number_input("Slot ve diğer oyunlar alanında toplam ne kadar çevrim yaptınız?", min_value=0.0, step=1.0)
        
        if st.button("Hesapla"):
            kalan_spor = max(spor_cevrim - ysporcevrim, 0)
            kalan_casino = max(casino_cevrim - ycasinocevrim, 0)
            kalan_slot_diger = max(sdlot_cevrim - ysdcevrim, 0)
            
            if ysporcevrim >= spor_cevrim or ycasinocevrim >= casino_cevrim or ysdcevrim >= sdlot_cevrim:
                st.success("✅ Çevrim Tamamlanmıştır!")
            else:
                st.warning("Kalan Çevrimler:")
                st.write(f"**Spor Çevrimi:** {kalan_spor:.2f} ₺")
                st.write(f"**Casino Çevrimi:** {kalan_casino:.2f} ₺")
                st.write(f"**Slot ve Diğer Oyunlar Çevrimi:** {kalan_slot_diger:.2f} ₺")

elif secim == "B":
    st.subheader("B) %15 Yatırım Bonusu")
    yatirim = st.number_input("Yatırım tutarını girin:", min_value=0.0, step=1.0)
    
    if yatirim > 0:
        bonus = yatirim * 0.15
        toplam = yatirim + bonus
        
        k_spor = 3
        k_casino = 4
        k_slot = 5
        
        spor_cevrim = toplam * k_spor
        casino_cevrim = toplam * k_casino
        slot_cevrim = toplam * k_slot
        
        st.info(f"Bonus: {bonus:.2f} ₺ | Toplam: {toplam:.2f} ₺")
        st.write(f"Gerekli Çevrimler: Spor: {spor_cevrim:.2f} ₺ | Casino: {casino_cevrim:.2f} ₺ | Slot: {slot_cevrim:.2f} ₺")
        
        y_spor = st.number_input("Spor alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_casino = st.number_input("Casino alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_slot = st.number_input("Slot alanında yapılan katılım:", min_value=0.0, step=1.0)
        
        if st.button("Hesapla"):
            kalan_spor = spor_cevrim
            kalan_casino = casino_cevrim
            kalan_slot = slot_cevrim
            
            kalan_spor -= y_spor
            kalan_casino -= y_spor * (k_casino / k_spor)
            kalan_slot -= y_spor * (k_slot / k_spor)
            
            kalan_spor -= y_casino * (k_spor / k_casino)
            kalan_casino -= y_casino
            kalan_slot -= y_casino * (k_slot / k_casino)
            
            kalan_spor -= y_slot * (k_spor / k_slot)
            kalan_casino -= y_slot * (k_casino / k_slot)
            kalan_slot -= y_slot
            
            kalan_spor = max(kalan_spor, 0)
            kalan_casino = max(kalan_casino, 0)
            kalan_slot = max(kalan_slot, 0)
            
            if kalan_spor == 0 and kalan_casino == 0 and kalan_slot == 0:
                st.success("✅ Çevrim Tamamlanmıştır!")
            else:
                st.warning("Kalan Çevrimler (doğru katsayı dönüşümüyle):")
                st.write(f"**Spor:** {kalan_spor:.2f} ₺")
                st.write(f"**Casino:** {kalan_casino:.2f} ₺")
                st.write(f"**Slot:** {kalan_slot:.2f} ₺")

elif secim == "C":
    st.subheader("C) Doğum Günü Bonusu")
    bonus = st.number_input("Bonus tutarını girin:", min_value=0.0, step=1.0)
    
    if bonus > 0:
        k_spor = 7
        k_casino = 20
        k_slot = 20
        
        spor_cevrim = bonus * k_spor
        casino_cevrim = bonus * k_casino
        slot_cevrim = bonus * k_slot
        
        st.info(f"Bonus: {bonus:.2f} ₺")
        st.write(f"Gerekli Çevrimler: Spor: {spor_cevrim:.2f} ₺ | Casino: {casino_cevrim:.2f} ₺ | Slot: {slot_cevrim:.2f} ₺")
        
        y_spor = st.number_input("Spor alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_casino = st.number_input("Casino alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_slot = st.number_input("Slot alanında yapılan katılım:", min_value=0.0, step=1.0)
        
        if st.button("Hesapla"):
            kalan_spor = spor_cevrim
            kalan_casino = casino_cevrim
            kalan_slot = slot_cevrim
            
            kalan_spor -= y_spor
            kalan_casino -= y_spor * (k_casino / k_spor)
            kalan_slot -= y_spor * (k_slot / k_spor)
            
            kalan_spor -= y_casino * (k_spor / k_casino)
            kalan_casino -= y_casino
            kalan_slot -= y_casino * (k_slot / k_casino)
            
            kalan_spor -= y_slot * (k_spor / k_slot)
            kalan_casino -= y_slot * (k_casino / k_slot)
            kalan_slot -= y_slot
            
            kalan_spor = max(kalan_spor, 0)
            kalan_casino = max(kalan_casino, 0)
            kalan_slot = max(kalan_slot, 0)
            
            if kalan_spor == 0 and kalan_casino == 0 and kalan_slot == 0:
                st.success("✅ Çevrim Tamamlanmıştır!")
            else:
                st.warning("Kalan Çevrimler:")
                st.write(f"**Spor:** {kalan_spor:.2f} ₺")
                st.write(f"**Casino:** {kalan_casino:.2f} ₺")
                st.write(f"**Slot:** {kalan_slot:.2f} ₺")

elif secim == "D":
    st.subheader("D) Aylık Vip Kayıp")
    bonus = st.number_input("Bonus tutarını girin:", min_value=0.0, step=1.0)
    
    if bonus > 0:
        k_spor = 5
        k_casino = 15
        k_slot = 25
        
        spor_cevrim = bonus * k_spor
        casino_cevrim = bonus * k_casino
        slot_cevrim = bonus * k_slot
        
        st.info(f"Bonus: {bonus:.2f} ₺")
        st.write(f"Gerekli Çevrimler: Spor: {spor_cevrim:.2f} ₺ | Casino: {casino_cevrim:.2f} ₺ | Slot: {slot_cevrim:.2f} ₺")
        
        y_spor = st.number_input("Spor alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_casino = st.number_input("Casino alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_slot = st.number_input("Slot alanında yapılan katılım:", min_value=0.0, step=1.0)
        
        if st.button("Hesapla"):
            kalan_spor = spor_cevrim
            kalan_casino = casino_cevrim
            kalan_slot = slot_cevrim
            
            kalan_spor -= y_spor
            kalan_casino -= y_spor * (k_casino / k_spor)
            kalan_slot -= y_spor * (k_slot / k_spor)
            
            kalan_spor -= y_casino * (k_spor / k_casino)
            kalan_casino -= y_casino
            kalan_slot -= y_casino * (k_slot / k_casino)
            
            kalan_spor -= y_slot * (k_spor / k_slot)
            kalan_casino -= y_slot * (k_casino / k_slot)
            kalan_slot -= y_slot
            
            kalan_spor = max(kalan_spor, 0)
            kalan_casino = max(kalan_casino, 0)
            kalan_slot = max(kalan_slot, 0)
            
            if kalan_spor == 0 and kalan_casino == 0 and kalan_slot == 0:
                st.success("✅ Çevrim Tamamlanmıştır!")
            else:
                st.warning("Kalan Çevrimler:")
                st.write(f"**Spor:** {kalan_spor:.2f} ₺")
                st.write(f"**Casino:** {kalan_casino:.2f} ₺")
                st.write(f"**Slot:** {kalan_slot:.2f} ₺")

elif secim == "E":
    st.subheader("E) Haftalık Kayıp")
    bonus = st.number_input("Bonus tutarını girin:", min_value=0.0, step=1.0)
    
    if bonus > 0:
        k_spor = 5
        k_casino = 15
        k_slot = 25
        
        spor_cevrim = bonus * k_spor
        casino_cevrim = bonus * k_casino
        slot_cevrim = bonus * k_slot
        
        st.info(f"Bonus: {bonus:.2f} ₺")
        st.write(f"Gerekli Çevrimler: Spor: {spor_cevrim:.2f} ₺ | Casino: {casino_cevrim:.2f} ₺ | Slot: {slot_cevrim:.2f} ₺")
        
        y_spor = st.number_input("Spor alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_casino = st.number_input("Casino alanında yapılan katılım:", min_value=0.0, step=1.0)
        y_slot = st.number_input("Slot alanında yapılan katılım:", min_value=0.0, step=1.0)
        
        if st.button("Hesapla"):
            kalan_spor = spor_cevrim
            kalan_casino = casino_cevrim
            kalan_slot = slot_cevrim
            
            kalan_spor -= y_spor
            kalan_casino -= y_spor * (k_casino / k_spor)
            kalan_slot -= y_spor * (k_slot / k_spor)
            
            kalan_spor -= y_casino * (k_spor / k_casino)
            kalan_casino -= y_casino
            kalan_slot -= y_casino * (k_slot / k_casino)
            
            kalan_spor -= y_slot * (k_spor / k_slot)
            kalan_casino -= y_slot * (k_casino / k_slot)
            kalan_slot -= y_slot
            
            kalan_spor = max(kalan_spor, 0)
            kalan_casino = max(kalan_casino, 0)
            kalan_slot = max(kalan_slot, 0)
            
            if kalan_spor == 0 and kalan_casino == 0 and kalan_slot == 0:
                st.success("✅ Çevrim Tamamlanmıştır!")
            else:
                st.warning("Kalan Çevrimler:")
                st.write(f"**Spor:** {kalan_spor:.2f} ₺")
                st.write(f"**Casino:** {kalan_casino:.2f} ₺")
                st.write(f"**Slot:** {kalan_slot:.2f} ₺")
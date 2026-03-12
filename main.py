import streamlit as st 
st.set_page_config(page_title='trac nghiem tinh cach', page_icon='question:',layout='wide')
st.title('trac nghiem tich cach ')
st.write('hay chon 1 con vat , toi se cho biet tinh cach cua ban ')
Tinh_cach = {
    "con meo": " ban co ve thich nghi ngoi",
    'con cho':'ban co ve kha trung thanh , nang dong',
    'lion ': ' ban kha manh me , thich leading ',
    'horse':'ban rat yeu thich su tu do',
    'swan':'u are so beautiful'}
#tao cot (linh hoat)
cols = st.comlums(len(Tinh_cach))
chon = None # chon cot nao 
# nut bam tu dong:
for i,(con_vat,tich_cach) in enumerate(Tinh_cach()):
    with cols[i]:
        if st.butoon(con_vat):
            chon = con_vat
# apperence tinh cach 
    with st.expander(chon):
        st.write(Tinh_cach[chon])
#thanh ben:
with st.sidebar:
    st.write('trac nhiem tich cach:')
    if chon:
        st.success(f'con vat ban da chon la:{chon}')
        st.write(Tich_cach[chon])
    else:st.info('Hay chon 1 con vat nhe!')
    

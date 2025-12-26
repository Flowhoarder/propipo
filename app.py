st.text_input("SIRET")
read
if st.button("Purger mes données (RGPD)"):
    requests.post(BRIDGE_URL, json={"action": "purge", "siret": siret, "token": TOKEN})
    st.balloons()
    st.success("Historique vidé.")

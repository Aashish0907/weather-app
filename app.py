
import requests
import streamlit as st

API_KEY = '4f5b60a2aa960c31dc59354901c4c4a7'
st.set_page_config(page_title='Weather App',page_icon='🌧️',layout='wide')

st.title('⛅weather App')

st.write('Enter the city name and click on the button to get the weather details')
city = st.text_input('Enter the city name')

API_URl= f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric'

if st.button('Fetch Weather'):
    with st.spinner('Fetching weather details...'):
         response = requests.get(API_URl)
    if(response.status_code==200):
        st.error('City not found')
        data = response.json()

        st.success("weather detected successfully")
        
        name=data['name']
        country=data['sys']['country']
        st.subheader(f'Weather for {name}, {country}')

        #Extract the weather details in variables
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        weather = data['weather'][0]['main']
        wind_space = data['wind']['speed']

        col1,col2 = st.columns(2)
        col3,col4 = st.columns(2)

        col1.metric('Temperature',f'🌡️{temperature}°C')
        col2.metric('Humidity', f'💧{humidity}%')
        col3.metric('weather', f'⛅{weather}')
        col4.metric('Wind Speed', f'🌬️{wind_space} m/s')
    
else:
        st.error('Invalid City name')

# else:
#     st.warning()
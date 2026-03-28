import requests

def get_weather():
    api_key = "YOUR_API_KEY_HERE"  # Replace with your real API key
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    
    city = input("Enter city name: ")
    complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"
    
    response = requests.get(complete_url)
    
    if response.status_code == 200:
        data = response.json()
        main = data['main']
        weather = data['weather'][0]
        
        print(f"\nCity: {city.capitalize()}")
        print(f"Temperature: {main['temp']}°C")
        print(f"Humidity: {main['humidity']}%")
        print(f"Description: {weather['description'].capitalize()}")
    else:
        print("\nCity Not Found. Please check the name.")

if __name__ == "__main__":
    get_weather()
  

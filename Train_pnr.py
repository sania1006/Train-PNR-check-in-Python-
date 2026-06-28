import requests
pnr = input("Enter 10-digit PNR Number: ").strip()

url = f"https://irctc-indian-railway-pnr-status.p.rapidapi.com/getPNRStatus/{pnr}"

headers = {
    "Content-Type": "application/json",
    "x-rapidapi-host": "irctc-indian-railway-pnr-status.p.rapidapi.com",
    "x-rapidapi-key": "11ad8c5d89msh4d23bc60aab5d8fp1dca94jsnb77dbeb88405"
}

try:
    response = requests.get(url, headers=headers)
    print("Status Code:", response.status_code)
    if response.status_code == 200:
        result = response.json()
        print("\nAPI Response:")
        print(result)
        if result.get("success"):
            data = result["data"]
            print("\n========== PNR DETAILS ==========")
            print("Train Number :", data.get("trainNumber"))
            print("Train Name   :", data.get("trainName"))
            print("From         :", data.get("sourceStation"))
            print("To           :", data.get("destinationStation"))
            print("Journey Date :", data.get("dateOfJourney"))
            print("Class        :", data.get("journeyClass"))
            print("Quota        :", data.get("quota"))

            print("\nPassenger Details")
            print("-" * 40)

            for passenger in data.get("passengerList", []):
                print("Passenger No   :", passenger.get("passengerSerialNumber"))
                print("Booking Status :", passenger.get("bookingStatus"))
                print("Current Status :", passenger.get("currentStatus"))
                print("-" * 40)
        else:
            print(result.get("message", "No data found"))

    else:
        print("Error:", response.text)

except Exception as e:
    print("Request Failed:", e)
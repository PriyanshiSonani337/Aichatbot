from flask import Flask, request
import requests

app = Flask(__name__)

VERIFY_TOKEN = "my_verify_token"
ACCESS_TOKEN = "EAAe1SPgJyvwBR1nDvZAkAalJYXhXRKqbsRdrtw1RpfboglY8VNk3En6Ddv98XUJ6OjSCcdIhZCJ2lRkx47BqAZCX8nEZABD8aVZAqHm2zH4aTQMZBRILwIZC9nCZA4ajls7DpMjfDeQRkR15BZA6rK5NQZALBhlpR8vhBnC5mPB105ns9DZC9JLJYpt7KKrRceZBErBDOtpSlim72SIairGsDUub6uuyWZClBbjMasLKw1oPfoFLjoXBFFp1jwFOTuTwsHh7NFczGTlUJ2LIqtlLaosmouQZDZD"
PHONE_NUMBER_ID = "1262232093629900"

@app.route("/webhook", methods=["GET"])
def verify_webhook():
    token = request.args.get("hub.verify_token")
    challange = request.args.get("hub.challange")

    if token == VERIFY_TOKEN:
        return challange
    return "Invalid verification token", 403

app.route("/webhook", methods=["POST"])
def receive_message():
    data = request.get_json()
    print(data)

    try:
        message = data[entry][0]["changes"][0]["value"]["messages"][0]
        sender_number = message["from"]
        user_text = message["text"]["body"]

        reply_text = "hello you said: " + user_text
        send_whatsapp_message(sender_number, reply_text)

    except exception as error:
        print("No message found: ", error)

    return "OK", 200

def send_whatsapp_message(to, text):
    url = "https://graph.facebook.com/v25.0/1262232093629900/messages"
    headers = {
        "authorization": f"Bearer {EAAe1SPgJyvwBR1nDvZAkAalJYXhXRKqbsRdrtw1RpfboglY8VNk3En6Ddv98XUJ6OjSCcdIhZCJ2lRkx47BqAZCX8nEZABD8aVZAqHm2zH4aTQMZBRILwIZC9nCZA4ajls7DpMjfDeQRkR15BZA6rK5NQZALBhlpR8vhBnC5mPB105ns9DZC9JLJYpt7KKrRceZBErBDOtpSlim72SIairGsDUub6uuyWZClBbjMasLKw1oPfoFLjoXBFFp1jwFOTuTwsHh7NFczGTlUJ2LIqtlLaosmouQZDZD}",
        "Content-Type": "application/json"
        }
    data = {
        "messaging_product" : "Whatsapp",
        "to": to,
        "type" : "text",
        "text" : {
            "body" : text
            }
        }
    response = requests.post(url, headers=headers, json=data)
    print(response.text)

if __name__ == "__main__":
    app.run(port=5000)

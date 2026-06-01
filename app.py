from flask import Flask, render_template, request, redirect
import random

app = Flask(__name__)

# Generate 100 unique tickets

available_tickets = random.sample(
    range(1000, 10000),
    100
)

# Purchased tickets

purchased_tickets = []

# Home Page

@app.route("/")
def home():

    return render_template(
        "index.html",
        tickets=available_tickets
    )


# Buy Ticket

@app.route("/buy", methods=["POST"])
def buy():

    name = request.form["name"]

    ticket = int(
        request.form["ticket"]
    )

    purchased_tickets.append(
        {
            "name": name,
            "ticket": ticket
        }
    )

    available_tickets.remove(ticket)

    return redirect("/players")


# View Players

@app.route("/players")
def players():

    return render_template(
        "players.html",
        players=purchased_tickets
    )


# Draw Lottery

@app.route("/draw")
def draw():

    if len(purchased_tickets) < 3:
        return "Need at least 3 players"

    winners = random.sample(
        purchased_tickets,
        3
    )

    prizes = [
        {
            "place": "🥇 First Prize",
            "amount": "₹1,00,000",
            "winner": winners[0]
        },
        {
            "place": "🥈 Second Prize",
            "amount": "₹50,000",
            "winner": winners[1]
        },
        {
            "place": "🥉 Third Prize",
            "amount": "₹10,000",
            "winner": winners[2]
        }
    ]

    return render_template(
        "results.html",
        prizes=prizes
    )


if __name__ == "__main__":
    app.run(debug=True)
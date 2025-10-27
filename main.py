from flask import Flask, render_template, request
import smtplib
import requests

# ✅ Blog posts API
response = requests.get("https://api.npoint.io/43644ec4f0013682fc0d")
data = response.json()

if isinstance(data, dict) and "posts" in data:
    posts = data["posts"]
else:
    posts = data


OWN_EMAIL = "hafsanasseb4@gmail.com"
OWN_PASSWORD = "your app password"

app = Flask(__name__)


@app.route('/')
def get_all_posts():
    return render_template("index.html", all_posts=posts)


@app.route("/post/<int:index>")
def show_post(index):
    requested_post = None
    for blog_post in posts:
        if blog_post.get("id") == index:
            requested_post = blog_post
    return render_template("post.html", post=requested_post)


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        data = request.form

   
        name = data.get("name")
        email = data.get("email")
        phone = data.get("phone")
        message = data.get("message")

        send_email(name, email, phone, message)
        return render_template("contact.html", msg_sent=True)

    return render_template("contact.html", msg_sent=False)

def send_email(name, email, phone, message):
    email_message = (
        f"Subject: New Message from Blog Contact Form\n\n"
        f"Name: {name}\n"
        f"Email: {email}\n"
        f"Phone: {phone}\n"
        f"Message:\n{message}"
    )

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(OWN_EMAIL, OWN_PASSWORD)
        connection.sendmail(
            from_addr=OWN_EMAIL,
            to_addrs=OWN_EMAIL,
            msg=email_message.encode("utf-8")
        )


if __name__ == "__main__":
    app.run(debug=True)

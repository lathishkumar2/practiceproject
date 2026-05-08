function bookNow() {
    alert("We will contact you soon!");
}

async function submitForm(event) {
    event.preventDefault();

    const name = document.getElementById("name").value;
    const phone = document.getElementById("phone").value;
    const message = document.getElementById("message").value;

    const response = await fetch("http://127.0.0.1:5000/contact", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            name: name,
            phone: phone,
            message: message
        })
    });

    const data = await response.json();

    alert(data.message);
}
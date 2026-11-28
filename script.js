// Ask the user before removing a product from the cart
function confirmRemove() {
    return confirm("Remove this item from the cart?");
}

// Check that the contact form is filled before submitting
function checkContactForm() {
    var name = document.getElementById("name").value;
    var email = document.getElementById("email").value;
    var message = document.getElementById("message").value;

    if (name == "" || email == "" || message == "") {
        alert("Please fill in all the fields.");
        return false;
    }
    return true;
}

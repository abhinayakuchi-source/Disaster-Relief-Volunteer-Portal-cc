// Disaster Relief Volunteer Portal JavaScript

// Mobile menu toggle
function toggleMenu() {
    const menu = document.getElementById("navMenu");

    if (menu) {
        menu.classList.toggle("active");
    }
}


// Show alert messages
function showMessage(message) {
    alert(message);
}


// Registration form validation
function validateRegister() {

    let name = document.getElementById("name");
    let email = document.getElementById("email");
    let password = document.getElementById("password");

    if (name && email && password) {

        if (name.value === "" || email.value === "" || password.value === "") {
            alert("Please fill all fields");
            return false;
        }

        if (password.value.length < 6) {
            alert("Password must contain at least 6 characters");
            return false;
        }
    }

    return true;
}


// Login validation
function validateLogin() {

    let email = document.getElementById("email");
    let password = document.getElementById("password");

    if (email && password) {

        if (email.value === "" || password.value === "") {
            alert("Please enter email and password");
            return false;
        }
    }

    return true;
}


// Dashboard card animation
document.addEventListener("DOMContentLoaded", function () {

    let cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.addEventListener("mouseover", function () {
            card.style.transform = "scale(1.05)";
        });

        card.addEventListener("mouseout", function () {
            card.style.transform = "scale(1)";
        });

    });

});


// Confirm logout
function logoutConfirm() {

    let result = confirm("Are you sure you want to logout?");

    if (result) {
        window.location.href = "/login";
    }

}
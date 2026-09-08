function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

function showPass() {
    let passinfo = document.getElementById("pass-login");
    let eyeinfo = document.querySelector("login-eye_dash");
    if (passinfo.type === "password") {
        passinfo.type = "text";
        eyeinfo.style.opacity = "0";
    }
    else {
        passinfo.type = "password";
        eyeinfo.style.opacity = "1";
    }
}

function getInfo() {
    console.log(userInput.value, passInput.value);
}

function checkInput() {
    if (userInput.value.length > 0 && passInput.value.length > 0) {
        submitInput.disabled = false;
    }
    else {
        submitInput.disabled = true;
    }
}

const passContainer = document.querySelector(".login-info_password");
const userInput = document.getElementById("user-login");
const passInput = document.getElementById("pass-login");
const submitInput = document.getElementById("login-submit");

userInput.addEventListener("input", checkInput);
passInput.addEventListener("input", checkInput);
submitInput.addEventListener("click", getInfo);
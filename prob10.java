// provided code sample
// -- issue deal with identification and authentication
if (inputPassword.equals(user.getPassword())) {
  //login sucess
}

// solution code

PasswordVerifier verifier = new PasswordVerifier();

if (inputPassword != null && user != null &&
    verifier.verifyPassword(
        inputPassword.toCharArray(),
        user.getPassword()
    )) {

    // Login success

} else {

    // Login failed
}

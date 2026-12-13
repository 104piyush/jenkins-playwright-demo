from playwright.sync_api import expect


def test_login_form_with_xpath(page):
    # Local demo page: no external website/network required.
    page.set_content("""
        <!DOCTYPE html>
        <html>
        <head><title>Jenkins Playwright Demo</title></head>
        <body>
            <h1>Demo Login</h1>
            <form id="login-form">
                <input id="username" name="username" type="text"
                       placeholder="Enter username">
                <input id="password" name="password" type="password"
                       placeholder="Enter password">
                <button id="login-button" type="submit">Login</button>
            </form>
            <p id="result"></p>
            <script>
                document.getElementById("login-form").addEventListener("submit", function(e) {
                    e.preventDefault();
                    const username = document.getElementById("username").value;
                    const password = document.getElementById("password").value;
                    document.getElementById("result").textContent =
                        (username === "demo" && password === "demo123")
                        ? "Login successful" : "Invalid credentials";
                });
            </script>
        </body>
        </html>
    """)

    page.locator("//input[@id='username']").fill("demo")
    page.locator("//input[@id='password']").fill("demo123")
    page.locator("//button[@id='login-button']").click()

    result = page.locator("//p[@id='result']")
    expect(result).to_have_text("Login successful")


def test_invalid_login_message(page):
    page.set_content("""
        <!DOCTYPE html>
        <html>
        <body>
            <form id="login-form">
                <input id="username" type="text">
                <input id="password" type="password">
                <button type="submit">Login</button>
            </form>
            <p id="result"></p>
            <script>
                document.getElementById("login-form").addEventListener("submit", function(e) {
                    e.preventDefault();
                    document.getElementById("result").textContent = "Invalid credentials";
                });
            </script>
        </body>
        </html>
    """)

    page.locator("//input[@id='username']").fill("wrong")
    page.locator("//input[@id='password']").fill("wrong123")
    page.locator("//button[@type='submit']").click()

    expect(page.locator("//p[@id='result']")).to_have_text(
        "Invalid credentials"
    )

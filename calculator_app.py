import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="iPhone Calculator",
    page_icon="🧮",
    layout="centered"
)

html_code = """
<!DOCTYPE html>
<html>
<head>
<style>
    body {
        margin: 0;
        background: #000000;
        display: flex;
        justify-content: center;
        align-items: center;
        height: 100vh;
        font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    }

    .calculator {
        width: 330px;
        background: #000000;
        border-radius: 35px;
        padding: 20px;
        box-sizing: border-box;
    }

    .display {
        width: 100%;
        height: 110px;
        background: #000000;
        color: white;
        font-size: 48px;
        text-align: right;
        border: none;
        outline: none;
        padding: 20px 10px;
        box-sizing: border-box;
    }

    .buttons {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 12px;
    }

    button {
        height: 65px;
        width: 65px;
        border: none;
        border-radius: 50%;
        font-size: 26px;
        cursor: pointer;
        color: white;
    }

    .gray {
        background: #a5a5a5;
        color: black;
    }

    .dark {
        background: #333333;
        color: white;
    }

    .orange {
        background: #ff9f0a;
        color: white;
    }

    .zero {
        grid-column: span 2;
        width: 142px;
        border-radius: 40px;
        text-align: left;
        padding-left: 25px;
    }

    button:active {
        filter: brightness(1.3);
    }
</style>
</head>

<body>
    <div class="calculator">
        <input type="text" class="display" id="display" value="0" readonly>

        <div class="buttons">
            <button class="gray" onclick="clearDisplay()">AC</button>
            <button class="gray" onclick="plusMinus()">±</button>
            <button class="gray" onclick="appendValue('%')">%</button>
            <button class="orange" onclick="appendValue('/')">÷</button>

            <button class="dark" onclick="appendValue('7')">7</button>
            <button class="dark" onclick="appendValue('8')">8</button>
            <button class="dark" onclick="appendValue('9')">9</button>
            <button class="orange" onclick="appendValue('*')">×</button>

            <button class="dark" onclick="appendValue('4')">4</button>
            <button class="dark" onclick="appendValue('5')">5</button>
            <button class="dark" onclick="appendValue('6')">6</button>
            <button class="orange" onclick="appendValue('-')">−</button>

            <button class="dark" onclick="appendValue('1')">1</button>
            <button class="dark" onclick="appendValue('2')">2</button>
            <button class="dark" onclick="appendValue('3')">3</button>
            <button class="orange" onclick="appendValue('+')">+</button>

            <button class="dark zero" onclick="appendValue('0')">0</button>
            <button class="dark" onclick="appendValue('.')">.</button>
            <button class="dark" onclick="appendValue('**')">^</button>
            <button class="orange" onclick="calculate()">=</button>
        </div>
    </div>

<script>
    let display = document.getElementById("display");

    function appendValue(value) {
        if (display.value === "0" && value !== ".") {
            display.value = value;
        } else {
            display.value += value;
        }
    }

    function clearDisplay() {
        display.value = "0";
    }

    function plusMinus() {
        if (display.value !== "0") {
            if (display.value.startsWith("-")) {
                display.value = display.value.slice(1);
            } else {
                display.value = "-" + display.value;
            }
        }
    }

    function calculate() {
        try {
            let expression = display.value;

            // Percent mode:
            // Example: 20%100 = 20
            if (expression.includes("%")) {
                let parts = expression.split("%");

                if (parts.length !== 2 || parts[0] === "" || parts[1] === "") {
                    display.value = "Error";
                    return;
                }

                let percent = Number(parts[0]);
                let number = Number(parts[1]);

                display.value = String(number * percent / 100);
            } else {
                display.value = String(eval(expression));
            }

        } catch {
            display.value = "Error";
        }
    }
</script>
</body>
</html>
"""

st.title("📱 iPhone Style Calculator")
components.html(html_code, height=650)
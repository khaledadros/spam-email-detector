const emailInput = document.getElementById("emailText");
const checkBtn = document.getElementById("checkBtn");
const resultBox = document.getElementById("resultBox");
const resultTitle = document.getElementById("resultTitle");
const resultConfidence = document.getElementById("resultConfidence");

const SAMPLE_PHISH =
    "URGENT: Your bank account has been suspended due to unusual login activity. Click http://verify-bank-security.com immediately to reset your password and restore access.";

const SAMPLE_PROMO =
    "Congratulations! You have been selected to win a FREE $1,000 Walmart Gift Card and iPhone 16 Pro! Click here now to claim your cash prize before midnight!";

const SAMPLE_HAM =
    "Hi team, please find the updated project report attached. Let me know if you have any feedback before tomorrow's review meeting at 2:00 PM.";

function showResult(type, title, subtitle = "") {
    resultBox.className = `result-box ${type}`;
    resultTitle.textContent = title;
    resultConfidence.textContent = subtitle;
}

document.getElementById("samplePhishBtn").addEventListener("click", () => {
    emailInput.value = SAMPLE_PHISH;
    resultBox.classList.add("hidden");
});

document.getElementById("samplePromoBtn").addEventListener("click", () => {
    emailInput.value = SAMPLE_PROMO;
    resultBox.classList.add("hidden");
});

document.getElementById("sampleHamBtn").addEventListener("click", () => {
    emailInput.value = SAMPLE_HAM;
    resultBox.classList.add("hidden");
});

document.getElementById("clearBtn").addEventListener("click", () => {
    emailInput.value = "";
    resultBox.classList.add("hidden");
});

checkBtn.addEventListener("click", async () => {
    const text = emailInput.value.trim();

    if (!text) {
        showResult("error", "Please enter email text first.");
        return;
    }

    checkBtn.disabled = true;
    checkBtn.textContent = "Analyzing...";

    try {
        const response = await fetch("/check", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ text })
        });

        const data = await response.json();

        if (!response.ok) {
            showResult("error", data.detail || "Server error occurred.");
            return;
        }

        const confText = data.confidence !== null ? `Model Confidence: ${data.confidence}%` : "";
        if (data.spam) {
            showResult("spam", "Spam / Phishing Detected", confText);
        } else {
            showResult("ham", "Legitimate Email (Not Spam)", confText);
        }
    } catch (err) {
        showResult("error", "Could not connect to the FastAPI backend.");
    } finally {
        checkBtn.disabled = false;
        checkBtn.textContent = "Analyze Email";
    }
});

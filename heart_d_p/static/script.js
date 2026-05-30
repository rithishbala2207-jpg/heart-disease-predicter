document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("predictionForm");
    const loader = document.getElementById('loader');
    const resultSection = document.getElementById('resultSection');
    const resultCard = document.getElementById('resultCard');
    const predictionResult = document.getElementById('predictionResult');
    const predictionProb = document.getElementById('predictionProb');
    const submitBtn = document.getElementById('submitBtn');

    form.addEventListener("submit", async (e) => {
        e.preventDefault();

        // Show loader, hide result section
        loader.style.display = 'block';
        resultSection.style.display = 'none';
        submitBtn.disabled = true;

        const formData = new FormData(form);
        const payload = Object.fromEntries(formData.entries());

        // Convert common numeric fields before sending
        // Note: The app.py also handles float conversion, but this ensures 
        // the client-side payloads are cleaner and more reliable.
        payload.age = Number(payload.age);
        payload.trestbps = Number(payload.trestbps);
        payload.chol = Number(payload.chol);
        payload.thalch = Number(payload.thalch);
        payload.oldpeak = Number(payload.oldpeak);
        payload.ca = Number(payload.ca);

        try {
            const response = await fetch("/predict", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });

            const result = await response.json();

            if (result.status === "success") {
                predictionResult.innerText = result.prediction;
                predictionProb.innerText = result.probability;
                
                // Styling based on result
                if (result.prediction === 'Heart Disease Detected') {
                    resultCard.className = 'result-card disease-detected';
                } else {
                    resultCard.className = 'result-card disease-none';
                }
                
                resultSection.style.display = "block";
            } else {
                alert('Error: ' + (result.message || 'An error occurred during prediction.'));
            }
        } catch (error) {
            console.error('Error in fetch:', error);
            alert('Could not connect to the backend server.');
        } finally {
            loader.style.display = 'none';
            submitBtn.disabled = false;
        }
    });

    // Basic range validation
    const numberInputs = form.querySelectorAll('input[type="number"]');
    numberInputs.forEach(input => {
        input.addEventListener('input', () => {
            if (input.value < parseFloat(input.min)) input.value = input.min;
            if (input.value > parseFloat(input.max)) input.value = input.max;
        });
    });
});

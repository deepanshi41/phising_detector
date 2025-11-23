document.getElementById('checkBtn').addEventListener('click', function() {
    const url = document.getElementById('urlInput').value;
    const resultEl = document.getElementById('result');
    const loadingEl = document.getElementById('loading');

    if (!url) {
        resultEl.textContent = 'Please enter a URL.';
        resultEl.className = '';
        return;
    }

    loadingEl.style.display = 'block';
    resultEl.textContent = '';

    setTimeout(() => {
        const features = extractFeatures(url);
        const prediction = predictPhishing(features);

        loadingEl.style.display = 'none';
        resultEl.textContent = `Result: ${prediction}`;
        resultEl.className = prediction === 'Phishing' ? 'phishing' : 'legitimate';

        if (prediction === 'Legitimate') {
            confetti({ particleCount: 100, spread: 70, origin: { y: 0.6 } });
        }
    }, 2000);  // Simulate delay for fun
});

function extractFeatures(url) {
    const hasHttps = url.startsWith('https://') ? 1 : -1;
    const urlLength = url.length > 54 ? 1 : 0;
    const hasAt = url.includes('@') ? 1 : -1;
    const hasSubdomain = (url.split('.').length - 1) > 2 ? 1 : -1;
    const hasDash = url.includes('-') ? 1 : -1;
    return { hasHttps, urlLength, hasAt, hasSubdomain, hasDash };
}

function predictPhishing(features) {
    let score = 0;
    if (features.hasHttps === -1) score += 2;
    if (features.urlLength === 1) score += 1;
    if (features.hasAt === 1) score += 2;
    if (features.hasSubdomain === 1) score += 1;
    if (features.hasDash === 1) score += 1;
    return score > 3 ? 'Phishing' : 'Legitimate';
}
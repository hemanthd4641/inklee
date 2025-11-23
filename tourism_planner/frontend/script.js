document.getElementById('plan-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    const input = document.getElementById('user-input').value;
    document.getElementById('summary').textContent = 'Loading...';
    document.getElementById('weather').textContent = '';
    document.getElementById('places').textContent = '';
    document.getElementById('error').textContent = '';

    try {
        const response = await fetch('/api/plan/', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: input })
        });
        const data = await response.json();
        if (data.error) {
            document.getElementById('error').textContent = data.error;
        }
        document.getElementById('summary').textContent = data.summary || '';
        if (data.weather) {
            document.getElementById('weather').textContent = `Weather: ${data.weather.temperature}°C, Rain chance: ${data.weather.precipitation_probability}%`;
        }
        if (data.places && data.places.length > 0) {
            document.getElementById('places').innerHTML = 'Places to visit:<ul>' + data.places.map(p => `<li>${p}</li>`).join('') + '</ul>';
        }
    } catch (err) {
        document.getElementById('summary').textContent = '';
        document.getElementById('error').textContent = 'Server error. Please try again.';
    }
});

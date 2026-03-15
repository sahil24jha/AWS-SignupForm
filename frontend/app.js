const express = require('express');
const path = require('path');

const app = express();
const port = 3000;

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve static HTML
app.use(express.static(path.join(__dirname, 'public')));

// Handle form submission
app.post('/submit', async (req, res) => {
    try {
        const response = await fetch('http://localhost:8000/submit', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(req.body)
        });

        const data = await response.json();
        res.json(data);

    } catch (error) {
        res.status(500).json({ message: "Error connecting to backend" });
    }
});

app.listen(port, () => {
    console.log(`Frontend running on http://localhost:${port}`);
});
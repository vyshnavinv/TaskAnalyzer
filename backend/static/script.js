function analyze() {
    let tasks = document.getElementById("taskInput").value;

    fetch(`/api/analyze/?tasks=${encodeURIComponent(tasks)}`)
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerText = JSON.stringify(data, null, 4);
    });
}

function suggest() {
    fetch(`/api/suggest/`)
    .then(res => res.json())
    .then(data => {
        document.getElementById("output").innerText = JSON.stringify(data, null, 4);
    });
}


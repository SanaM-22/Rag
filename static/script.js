async function uploadPDF() {

    const file = document.getElementById("pdfFile").files[0];

    const formData = new FormData();

    formData.append("file", file);

    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const result = await response.json();

    alert(result.message);
}

async function askQuestion() {

    const question = document.getElementById("question").value;

    const response = await fetch("/ask", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            question: question
        })

    });

    const result = await response.json();

    document.getElementById("answer").innerHTML = result.answer;
}
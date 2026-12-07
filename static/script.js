
const API_BASE_URL = "";
// HTML elements
const pdfUpload = document.getElementById("pdf-upload");
const fileName = document.getElementById("file-name");
const uploadButton = document.getElementById("upload-button");
const uploadStatus = document.getElementById("upload-status");

const questionInput = document.getElementById("question-input");
const sendButton = document.getElementById("send-button");
const chatMessages = document.getElementById("chat-messages");


// Store selected file and upload status
let selectedFile = null;
let documentUploaded = false;


// ======================================
// 1. Select PDF
// ======================================

pdfUpload.addEventListener("change", function () {

    selectedFile = pdfUpload.files[0];

    if (!selectedFile) {
        fileName.textContent = "No document selected";
        return;
    }

    if (
        selectedFile.type !== "application/pdf" &&
        !selectedFile.name.toLowerCase().endsWith(".pdf")
    ) {
        selectedFile = null;
        pdfUpload.value = "";
        fileName.textContent = "No document selected";
        uploadStatus.textContent = "Please select a PDF file.";
        uploadStatus.style.color = "#dc2626";
        return;
    }

    documentUploaded = false;

    fileName.textContent = selectedFile.name;
    uploadStatus.textContent = "";
});


// ======================================
// 2. Upload PDF
// ======================================


uploadButton.addEventListener("click", async function () {

    if (!selectedFile) {
        uploadStatus.textContent = "Please select a PDF first.";
        uploadStatus.style.color = "#dc2626";
        return;
    }

    const formData = new FormData();
    formData.append("file", selectedFile);

    uploadButton.disabled = true;
    uploadButton.textContent = "Processing...";

    uploadStatus.textContent =
        "Uploading and processing your document. Please wait...";

    uploadStatus.style.color = "#2563eb";

    try {

        const response = await fetch("/upload", {
            method: "POST",
            body: formData
        });

        // Read response as plain text first
        const responseText = await response.text();

        console.log("Upload HTTP Status:", response.status);
        console.log("Upload Response:", responseText);

        // Check whether response contains valid JSON
        let result;

        try {
            result = responseText
                ? JSON.parse(responseText)
                : null;
        } catch (parseError) {
            throw new Error(
                `Backend returned invalid JSON. HTTP Status: ${response.status}. Response: ${responseText || "Empty response"}`
            );
        }

        if (!response.ok) {
            throw new Error(
                result?.detail || `Upload failed. HTTP Status: ${response.status}`
            );
        }

        if (!result) {
            throw new Error("Backend returned an empty response.");
        }

        documentUploaded = true;

        uploadStatus.textContent =
            "Document uploaded and processed successfully!";

        uploadStatus.style.color = "#15803d";

        addMessage(
            "assistant",
            `Document "${result.document}" uploaded successfully. You can now ask questions about it.`
        );

    } catch (error) {

        documentUploaded = false;

        console.error("Upload Error:", error);

        uploadStatus.textContent = error.message;
        uploadStatus.style.color = "#dc2626";

    } finally {

        uploadButton.disabled = false;
        uploadButton.textContent = "Upload Document";

    }

});

// ======================================
// 3. Add Chat Message
// ======================================

function addMessage(sender, message, sources = []) {

    // Remove welcome message
    const welcomeMessage =
        chatMessages.querySelector(".welcome-message");

    if (welcomeMessage) {
        welcomeMessage.remove();
    }

    const messageContainer = document.createElement("div");

    messageContainer.style.marginBottom = "20px";
    messageContainer.style.padding = "15px";
    messageContainer.style.borderRadius = "10px";
    messageContainer.style.maxWidth = "85%";
    messageContainer.style.lineHeight = "1.6";
    messageContainer.style.whiteSpace = "pre-wrap";
    messageContainer.style.overflowWrap = "anywhere";

    if (sender === "user") {

        messageContainer.style.marginLeft = "auto";
        messageContainer.style.background = "#e0e7ff";
        messageContainer.style.color = "#1e1b4b";

    } else {

        messageContainer.style.marginRight = "auto";
        messageContainer.style.background = "#f1f5f9";
        messageContainer.style.color = "#1e293b";

    }

    const senderTitle = document.createElement("strong");

    senderTitle.textContent =
        sender === "user" ? "You" : "AI Assistant";

    senderTitle.style.display = "block";
    senderTitle.style.marginBottom = "7px";

    const messageText = document.createElement("div");

    // Use textContent to safely display model output
    messageText.textContent = message;

    messageContainer.appendChild(senderTitle);
    messageContainer.appendChild(messageText);

    // Display source references
    if (sources.length > 0) {

        const sourceContainer = document.createElement("div");

        sourceContainer.style.marginTop = "12px";
        sourceContainer.style.fontSize = "12px";

        const sourceHeading = document.createElement("strong");

        sourceHeading.textContent = "Sources:";

        sourceContainer.appendChild(sourceHeading);

        sources.forEach(function (source) {

            const sourceItem = document.createElement("p");

            sourceItem.style.marginTop = "6px";

            sourceItem.textContent =
                `${source.document} | Page ${source.page} | Similarity: ${source.similarity}`;

            sourceContainer.appendChild(sourceItem);

        });

        messageContainer.appendChild(sourceContainer);

    }

    chatMessages.appendChild(messageContainer);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// ======================================
// 4. Ask Question
// ======================================

async function askQuestion() {

    const question = questionInput.value.trim();

    if (!question) {
        return;
    }

    if (!documentUploaded) {

        addMessage(
            "assistant",
            "Please upload and process a PDF document before asking questions."
        );

        return;
    }

    addMessage("user", question);

    questionInput.value = "";

    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    try {

        const response = await fetch(`${API_BASE_URL}/ask`, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.detail || "Unable to get an answer."
            );
        }

        addMessage(
            "assistant",
            result.answer,
            result.sources
        );

    } catch (error) {

        addMessage(
            "assistant",
            `Error: ${error.message}`
        );

    } finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send";
        questionInput.focus();

    }

}


// ======================================
// 5. Send Button Click
// ======================================

sendButton.addEventListener("click", askQuestion);


// ======================================
// 6. Enter Key Support
// ======================================

questionInput.addEventListener("keydown", function (event) {

    if (event.key === "Enter") {
        askQuestion();
    }

});

const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");
const statusText = document.getElementById("status");
const transcriptText = document.getElementById("transcript");
const replyText = document.getElementById("reply");
const audioPlayback = document.getElementById("audioPlayback");

let microphone;
let recorder;
let audioChunks = [];


startBtn.onclick = async function() {

    try {
        microphone = await navigator.mediaDevices.getUserMedia({ audio: true });

        audioChunks = [];
        recorder = new MediaRecorder(microphone);

        recorder.ondataavailable = function(event) {
            audioChunks.push(event.data);
        };

        recorder.onstop = async function() {

            const audio = new Blob(audioChunks, { type: "audio/webm" });
            const formData = new FormData();

            formData.append("audio", audio);

            try {
                statusText.textContent = "Transcribing...";

                const response = await fetch("/transcribe", {
                    method: "POST",
                    body: formData
                });

                const result = await response.json();

                if (!response.ok) throw new Error(result.error);

                transcriptText.textContent = result.transcript;

                if (result.transcript === "") {
                    throw new Error("No speech");
                }

                statusText.textContent = "Thinking...";

                const aiResponse = await fetch("/ask", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ message: result.transcript })
                });

                const aiResult = await aiResponse.json();

                if (!aiResponse.ok) throw new Error(aiResult.error);

                replyText.textContent = aiResult.reply;

                statusText.textContent = "Preparing voice...";

                const speech = await fetch("/speak", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ text: aiResult.reply })
                });

                if (!speech.ok) throw new Error("Speech failed");

                audioPlayback.src = URL.createObjectURL(await speech.blob());
                await audioPlayback.play();

                statusText.textContent = "Speaking!";

            } catch (error) {
                console.log(error);
                statusText.textContent = "Something went wrong!";
            }

            microphone.getTracks().forEach(track => track.stop());

            startBtn.disabled = false;
            stopBtn.disabled = true;
        };

        recorder.start();

        let currentRecorder = recorder;
        setTimeout(function() {
            if (currentRecorder.state === "recording") {
                currentRecorder.stop();
            }
        }, 5000);

        statusText.textContent = "Listening...";
        startBtn.disabled = true;
        stopBtn.disabled = false;

    } catch (error) {
        console.log(error);
        statusText.textContent = "Microphone error!";
    }
};


stopBtn.onclick = function() {

    if (recorder && recorder.state === "recording") {
        recorder.stop();
        statusText.textContent = "Processing...";
    }

};

audioPlayback.onended = function() {
    startBtn.click();
};
function encode(){

    let formData = new FormData();
    formData.append("image", document.getElementById("image").files[0]);
    formData.append("text", document.getElementById("text").value);

    fetch("/encode", {
        method: "POST",
        body: formData
    })
    .then(res => res.blob())
    .then(blob => {

        let link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = "encoded.png";
        link.click();

        alert("Encoded Image Downloaded Successfully!");
    });
}


function decode(){

    let formData = new FormData();
    formData.append("image", document.getElementById("image").files[0]);

    fetch("/decode", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {

        document.getElementById("result").innerText =
            "Hidden Text : " + data.text;

        document.getElementById("player").src = data.audio;
    });
}

import React, { useState } from "react";

function Predict() {
  const [image, setImage] = useState(null);
  const [result, setResult] = useState("");

  const handleChange = (e) => {
    console.log("Image selected:", e.target.files[0]); // ✅ debug
    setImage(e.target.files[0]);
  };

  const handleUpload = async () => {

    console.log("Button clicked"); // ✅ debug

    if (!image) {
      alert("Please select an image");
      return;
    }

    const formData = new FormData();
    formData.append("image", image);

    try {
      console.log("Sending request..."); // ✅ debug

      const response = await fetch("http://127.0.0.1:8000/api/predict/", {
        method: "POST",
        body: formData
      });

      console.log("Response received"); // ✅ debug

      const data = await response.json();
      console.log("Response data:", data); // ✅ debug

      if (response.ok) {
        setResult(data.result);
      } else {
        alert(data.error);
      }

    } catch (error) {
      console.log("ERROR:", error);
      alert("Server Error");
    }
  };

  return (
    <div style={{ textAlign: "center", marginTop: "50px" }}>

      <h2>Deepfake Detection</h2>

      <input type="file" onChange={handleChange} />

      <br /><br />

      <button type="button" onClick={handleUpload}>
        Upload & Predict
      </button>

      <h3>{result}</h3>

    </div>
  );
}

export default Predict;
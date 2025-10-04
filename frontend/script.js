document.getElementById("uploadForm").addEventListener("submit", async (e) => {
e.preventDefault();

const fileInput = document.getElementById("pdfFile");
const format = document.querySelector("input[name='format']:checked").value;
const status = document.getElementById("status");
const preview = document.getElementById("preview");

preview.textContent = "";
preview.style.display = "none";

if (!fileInput.files.length) {
status.textContent = "❗ لطفاً یک فایل PDF انتخاب کنید.";
status.style.color = "red";
return;
}

const formData = new FormData();
formData.append("file", fileInput.files[0]);
formData.append("format", format);

status.textContent = "⏳ در حال پردازش فایل...";
status.style.color = "#333";

try {
const response = await fetch("/api/extract", {
    method: "POST",
    body: formData,
});

if (!response.ok) {
    throw new Error("خطا در دریافت پاسخ از سرور.");
}

const blob = await response.blob();
const extension = format === "html" ? "html" : "txt";

// ✅ Show preview if text-based
if (extension === "txt" || extension === "html") {
    const text = await blob.text();
    preview.innerHTML = format === "html" ? text : `<pre>${text}</pre>`;
    preview.style.display = "block";
}

// ✅ Trigger download
const downloadLink = document.createElement("a");
downloadLink.href = URL.createObjectURL(blob);
downloadLink.download = `خروجی_تمیز.${extension}`;
downloadLink.click();

status.textContent = "✅ فایل با موفقیت استخراج شد!";
status.style.color = "green";
} catch (error) {
console.error(error);
status.textContent = "❌ خطا در پردازش فایل. لطفاً دوباره تلاش کنید.";
status.style.color = "red";
}
});

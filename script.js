let currentSlide = 0;
const slides = document.querySelectorAll(".slide");
const BACKEND_URL = "http://127.0.0.1:5000/aqi";

// slide control
function showSlide(index) {
  slides.forEach(s => s.classList.remove("active"));
  slides[index].classList.add("active");
}

function nextSlide() {
  currentSlide = (currentSlide + 1) % slides.length;
  showSlide(currentSlide);
}

function prevSlide() {
  currentSlide = (currentSlide - 1 + slides.length) % slides.length;
  showSlide(currentSlide);
}

// location AQI
function getLocation() {
  if (!navigator.geolocation) {
    alert("GPS not supported");
    return;
  }

  navigator.geolocation.getCurrentPosition(
    pos => {
      const lat = pos.coords.latitude;
      const lon = pos.coords.longitude;

      fetch(`${BACKEND_URL}?lat=${lat}&lon=${lon}`)
        .then(res => res.json())
        .then(data => {
          document.getElementById("loc-aqi").innerText = data.aqi;
          document.getElementById("loc-pm25").innerText = data.pm25;
          document.getElementById("loc-pm10").innerText = data.pm10;

          const statusEl = document.getElementById("loc-status");
          statusEl.innerText = data.status;
          statusEl.className = "status";
        })
        .catch(() => alert("Backend error"));
    },
    () => alert("Location access denied")
  );
}

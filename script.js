document.addEventListener("DOMContentLoaded", function () {

    // ================= CATEGORY CLICK =================
    const categories = document.querySelectorAll(".category");

    categories.forEach(function (category) {
        category.addEventListener("click", function () {
            const name = this.querySelector("h4")?.innerText;
            if (name) {
                alert(name + " section clicked!");
            }
        });
    });


    // ================= STICKY NAVBAR =================
    const navbar = document.querySelector(".navbar");

    window.addEventListener("scroll", function () {
        if (navbar) {
            if (window.scrollY > 50) {
                navbar.style.boxShadow = "0 4px 10px rgba(0,0,0,0.3)";
            } else {
                navbar.style.boxShadow = "none";
            }
        }
    });


    // ================= ROLE CARD HOVER =================
    const roleCards = document.querySelectorAll(".role-card");

    roleCards.forEach(function (card) {
        card.addEventListener("mouseenter", function () {
            card.style.transform = "translateY(-10px)";
            card.style.transition = "0.3s ease";
        });

        card.addEventListener("mouseleave", function () {
            card.style.transform = "translateY(0)";
        });
    });


    // ================= BUTTON LOADING EFFECT =================
    const buttons = document.querySelectorAll(".btn");

    buttons.forEach(function (button) {
        button.addEventListener("click", function () {
            button.innerText = "Loading...";
        });
    });


    // ================= PAGE FADE IN =================
    document.body.style.opacity = "0";
    document.body.style.transition = "opacity 0.8s ease";

    setTimeout(function () {
        document.body.style.opacity = "1";
    }, 200);


    // ================= PRODUCT SYSTEM =================

    let products = [];
    const tabs = document.querySelectorAll(".tab");

    window.showProducts = function () {
        document.getElementById("products").style.display = "block";
        document.getElementById("formSection").style.display = "none";
        if (tabs[0]) tabs[0].classList.add("active");
        if (tabs[1]) tabs[1].classList.remove("active");
    };

    window.showForm = function () {
        document.getElementById("products").style.display = "none";
        document.getElementById("formSection").style.display = "block";
        if (tabs[1]) tabs[1].classList.add("active");
        if (tabs[0]) tabs[0].classList.remove("active");
    };

    function generateBatch(name) {
        const code = name.substring(0, 3).toUpperCase();
        const num = Math.floor(Math.random() * 900 + 100);
        return code + "-2026-" + num;
    }

    window.addProduct = function () {

        const name = document.getElementById("name").value;
        const category = document.getElementById("category").value;
        const quantity = document.getElementById("quantity").value;
        const unit = document.getElementById("unit").value;
        const date = document.getElementById("date").value;
        const status = document.getElementById("status").value;

        if (!name || !category || !quantity || !unit || !date || !status) {
            alert("Please fill all fields!");
            return;
        }

        const batch = generateBatch(name);

        const product = { name, category, quantity, unit, date, status, batch };

        products.push(product);

        renderProducts();
        showQR(product);
        clearForm();
    };

    function clearForm() {
        document.getElementById("name").value = "";
        document.getElementById("category").value = "";
        document.getElementById("quantity").value = "";
        document.getElementById("unit").value = "";
        document.getElementById("date").value = "";
        document.getElementById("status").value = "";
    }

    function renderProducts() {
        const grid = document.getElementById("productGrid");
        grid.innerHTML = "";

        products.forEach(function (p) {

            const card = document.createElement("div");
            card.className = "product-card";

            card.innerHTML = `
                <h3>${p.name} <span class="status">${p.status}</span></h3>
                <p>${p.category}</p>
                <br>
                <p><strong>Batch:</strong> ${p.batch}</p>
                <p><strong>Quantity:</strong> ${p.quantity} ${p.unit}</p>
                <p><strong>Harvest:</strong> ${p.date}</p>
                <button class="btn">View QR Code</button>
            `;

            card.querySelector("button").addEventListener("click", function () {
                showQR(p);
            });

            grid.appendChild(card);
        });
    }

    window.showQR = function (product) {
        document.getElementById("qrModal").style.display = "flex";

        const qrContainer = document.getElementById("qrcode");
        qrContainer.innerHTML = "";

        new QRCode(qrContainer, {
            text: JSON.stringify(product),
            width: 200,
            height: 200
        });
    };

    window.closeQR = function () {
        document.getElementById("qrModal").style.display = "none";
    };

    showProducts();

});
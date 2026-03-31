const state = {
  catalog: [],
  selectedGame: null,
  selectedPackage: null,
  telegramUserId: 900000001,
  isTelegram: false,
  isSubmitting: false,
};

const elements = {
  gameGrid: document.getElementById("game-grid"),
  packageGrid: document.getElementById("package-grid"),
  playerId: document.getElementById("player-id"),
  selectedGameLabel: document.getElementById("selected-game-label"),
  summaryGame: document.getElementById("summary-game"),
  summaryPackage: document.getElementById("summary-package"),
  summaryPrice: document.getElementById("summary-price"),
  summaryStatus: document.getElementById("summary-status"),
  submitButton: document.getElementById("submit-button"),
  orderForm: document.getElementById("order-form"),
  statusBanner: document.getElementById("status-banner"),
  historyList: document.getElementById("history-list"),
  refreshHistory: document.getElementById("refresh-history"),
  modeBadge: document.getElementById("mini-app-mode"),
  userName: document.getElementById("telegram-user-name"),
  userId: document.getElementById("telegram-user-id"),
};

const fallbackCatalog = [
  {
    key: "pubg",
    title: "PUBG Mobile",
    subtitle: "UC top-up",
    accent: "#0f766e",
    packages: [
      { label: "60 UC", amount: 60, price: 11000 },
      { label: "325 UC", amount: 325, price: 52000 },
      { label: "660 UC", amount: 660, price: 99000 },
    ],
  },
  {
    key: "mlbb",
    title: "Mobile Legends",
    subtitle: "Diamond top-up",
    accent: "#1d4ed8",
    packages: [
      { label: "86 Diamond", amount: 86, price: 16000 },
      { label: "172 Diamond", amount: 172, price: 31000 },
      { label: "706 Diamond", amount: 706, price: 118000 },
    ],
  },
  {
    key: "freefire",
    title: "Free Fire",
    subtitle: "Diamond top-up",
    accent: "#ea580c",
    packages: [
      { label: "100 Diamond", amount: 100, price: 12000 },
      { label: "310 Diamond", amount: 310, price: 33000 },
      { label: "1060 Diamond", amount: 1060, price: 109000 },
    ],
  },
];

document.addEventListener("DOMContentLoaded", init);

async function init() {
  setupTelegram();
  bindEvents();
  await loadCatalog();
  await loadOrderHistory();
  syncFormState();
}

function setupTelegram() {
  const tg = window.Telegram?.WebApp;
  if (!tg) {
    elements.modeBadge.textContent = "Brauzer testi";
    return;
  }

  state.isTelegram = true;
  // Mini App ichida Telegram UI elementlari bilan ishlaymiz.
  tg.ready();
  tg.expand();
  tg.setHeaderColor("#0f766e");
  tg.setBackgroundColor("#f6efe5");
  tg.MainButton.setText("Buyurtmani tasdiqlash");
  tg.onEvent("mainButtonClicked", () => {
    void handleOrderSubmit();
  });

  const user = tg.initDataUnsafe?.user;
  if (user?.id) {
    state.telegramUserId = user.id;
    elements.userName.textContent = `${user.first_name ?? ""} ${user.last_name ?? ""}`.trim() || user.username || "Telegram user";
    elements.userId.textContent = `Telegram ID: ${user.id}`;
    elements.modeBadge.textContent = "Telegram ichida";
  }
}

function bindEvents() {
  elements.orderForm.addEventListener("submit", async (event) => {
    event.preventDefault();
    await handleOrderSubmit();
  });

  elements.playerId.addEventListener("input", syncFormState);
  elements.refreshHistory.addEventListener("click", async () => {
    await loadOrderHistory();
  });
}

async function loadCatalog() {
  try {
    const response = await fetch("/api/catalog");
    if (!response.ok) {
      throw new Error("Catalog yuklanmadi");
    }

    const data = await response.json();
    state.catalog = data.items;
  } catch (error) {
    console.warn("Fallback catalog ishlatildi:", error);
    state.catalog = fallbackCatalog;
    showBanner("Backend catalog mavjud emas. Demo katalog ishlatildi.", "error");
  }

  renderGames();
  if (state.catalog.length > 0) {
    selectGame(state.catalog[0].key);
  }
}

function renderGames() {
  elements.gameGrid.innerHTML = "";
  state.catalog.forEach((game) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `game-card ${state.selectedGame?.key === game.key ? "active" : ""}`;
    button.innerHTML = `
      <div class="game-accent" style="background:${game.accent};"></div>
      <h3>${game.title}</h3>
      <p>${game.subtitle}</p>
    `;
    button.addEventListener("click", () => selectGame(game.key));
    elements.gameGrid.appendChild(button);
  });
}

function selectGame(gameKey) {
  state.selectedGame = state.catalog.find((item) => item.key === gameKey) || null;
  state.selectedPackage = state.selectedGame?.packages?.[0] || null;

  renderGames();
  renderPackages();
  syncSummary();
  syncFormState();
}

function renderPackages() {
  elements.packageGrid.innerHTML = "";
  if (!state.selectedGame) {
    elements.selectedGameLabel.textContent = "Avval o‘yin tanlang";
    return;
  }

  elements.selectedGameLabel.textContent = state.selectedGame.title;
  state.selectedGame.packages.forEach((pkg) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `package-button ${state.selectedPackage?.label === pkg.label ? "active" : ""}`;
    button.innerHTML = `
      <strong>${pkg.label}</strong>
      <span>${formatCurrency(pkg.price)}</span>
    `;
    button.addEventListener("click", () => {
      state.selectedPackage = pkg;
      renderPackages();
      syncSummary();
      syncFormState();
    });
    elements.packageGrid.appendChild(button);
  });
}

function syncSummary() {
  elements.summaryGame.textContent = state.selectedGame?.title || "Tanlanmagan";
  elements.summaryPackage.textContent = state.selectedPackage?.label || "Tanlanmagan";
  elements.summaryPrice.textContent = formatCurrency(state.selectedPackage?.price || 0);
  elements.summaryStatus.textContent = isFormValid() ? "Yuborishga tayyor" : "Ma’lumot yetarli emas";
}

function syncFormState() {
  const valid = isFormValid();
  elements.submitButton.disabled = !valid || state.isSubmitting;

  const tg = window.Telegram?.WebApp;
  if (!tg) {
    return;
  }

  if (valid && !state.isSubmitting) {
    tg.MainButton.show();
  } else {
    tg.MainButton.hide();
  }
}

function isFormValid() {
  return Boolean(state.selectedGame && state.selectedPackage && elements.playerId.value.trim());
}

async function handleOrderSubmit() {
  if (!isFormValid() || state.isSubmitting) {
    showBanner("Player ID va paket tanlang.", "error");
    return;
  }

  state.isSubmitting = true;
  showBanner("Buyurtma yaratilmoqda...", "success");
  syncFormState();

  try {
    const payload = {
      telegram_id: state.telegramUserId,
      game: state.selectedGame.key,
      player_id: elements.playerId.value.trim(),
      package_name: state.selectedPackage.label,
      amount: state.selectedPackage.amount,
      price: state.selectedPackage.price,
    };

    const order = await apiRequest("/api/orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    // Demo oqim: pending -> paid -> completed statuslarini ketma-ket ko‘rsatamiz.
    await wait(700);
    await apiRequest(`/api/payments/mock/${order.id}`, { method: "POST" });
    await wait(600);
    await apiRequest(`/api/orders/${order.id}/status`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ status: "completed" }),
    });

    showBanner(`Order #${order.id} muvaffaqiyatli yakunlandi.`, "success");
    elements.orderForm.reset();
    elements.playerId.value = "";
    await loadOrderHistory();
    syncSummary();
  } catch (error) {
    console.error(error);
    showBanner("Buyurtma yuborishda xatolik yuz berdi.", "error");
  } finally {
    state.isSubmitting = false;
    syncFormState();
  }
}

async function loadOrderHistory() {
  elements.historyList.innerHTML = `<div class="empty-state">Tarix yuklanmoqda...</div>`;
  try {
    // Frontend history'ni to‘g‘ridan-to‘g‘ri backend API dan oladi.
    const data = await apiRequest(`/api/orders?telegram_id=${state.telegramUserId}`);
    renderHistory(data.items || []);
  } catch (error) {
    console.error(error);
    elements.historyList.innerHTML = `
      <div class="empty-state">
        Order history hozircha yuklanmadi. Backend ishga tushganini tekshiring.
      </div>
    `;
  }
}

function renderHistory(items) {
  if (!items.length) {
    elements.historyList.innerHTML = `
      <div class="empty-state">
        Hozircha buyurtmalar yo‘q. Birinchi top-up'ni shu yerdan boshlang.
      </div>
    `;
    return;
  }

  elements.historyList.innerHTML = "";
  items.forEach((order) => {
    const item = document.createElement("article");
    item.className = "history-item";
    item.innerHTML = `
      <div class="history-item-head">
        <div>
          <h3>${titleCase(order.game)} · ${order.package_name}</h3>
          <p>Player ID: ${order.player_id}</p>
          <p>Miqdor: ${order.amount} | Narx: ${formatCurrency(order.price)}</p>
          <p>Yaratilgan vaqt: ${formatDate(order.created_at)}</p>
        </div>
        <span class="status-chip status-${order.status}">${order.status}</span>
      </div>
    `;
    elements.historyList.appendChild(item);
  });
}

async function apiRequest(url, options = {}) {
  const response = await fetch(url, options);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

function showBanner(message, type) {
  elements.statusBanner.textContent = message;
  elements.statusBanner.className = `status-banner ${type}`;
  elements.statusBanner.classList.remove("hidden");
}

function formatCurrency(value) {
  return new Intl.NumberFormat("uz-UZ").format(value) + " so‘m";
}

function formatDate(value) {
  return new Date(value).toLocaleString("uz-UZ");
}

function titleCase(value) {
  return value
    .replace(/_/g, " ")
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

function wait(ms) {
  return new Promise((resolve) => {
    window.setTimeout(resolve, ms);
  });
}

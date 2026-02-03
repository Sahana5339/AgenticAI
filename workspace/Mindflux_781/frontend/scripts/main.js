import ApiService from "../services/apiService.js";

const propertyList = document.getElementById("propertyList");
const addPropertyBtn = document.getElementById("addPropertyBtn");
const propertyModal = document.getElementById("propertyModal");
const closeModalBtn = document.getElementById("closeModalBtn");
const propertyForm = document.getElementById("propertyForm");
const modalTitle = document.getElementById("modalTitle");
const deleteConfirmModal = document.getElementById("deleteConfirmModal");
const confirmDeleteBtn = document.getElementById("confirmDeleteBtn");
const cancelDeleteBtn = document.getElementById("cancelDeleteBtn");

let propertyToDeleteId = null;

let editPropertyId = "";
document.addEventListener("DOMContentLoaded", () => {
  loadProperties();
});

async function loadProperties() {
  try {
    const properties = await ApiService.get("/properties/");
    renderProperties(properties);
  } catch (error) {
    console.error("Error fetching properties:", error);
    propertyList.innerHTML = `<p class="error-text">Failed to load properties.</p>`;
  }
}

function renderProperties(properties = []) {
  if (!properties.length) {
    propertyList.innerHTML = `<p>No properties found. Add a new one!</p>`;
    return;
  }

  propertyList.innerHTML = properties
    .map(
      (property) => `
        <div class="property-card">
          <div class="property-info">
            <h3>${escapeHtml(property.address)}</h3>
            <p><strong>City:</strong> ${escapeHtml(property.city)}</p>
            <p><strong>State:</strong> ${escapeHtml(property.state)}</p>
            <p><strong>Zip Code:</strong> ${escapeHtml(property.zip_code)}</p>
            <p><strong>Rent Amount:</strong> $${escapeHtml(property.rent_amount)}</p>
            <p><strong>Bedrooms:</strong> <i class="fa-solid fa-bed"></i> ${escapeHtml(property.number_of_bedrooms)}</p>
            <p><strong>Bathrooms:</strong> <i class="fa-solid fa-bath"></i> ${escapeHtml(property.number_of_bathrooms)}</p>
            <p><strong>Available:</strong> ${
              property.is_available ? "✅ Yes" : "❌ No"
            }</p>
          </div>
          <div class="property-actions">
            <button
              class="btn-edit"
              data-action="edit"
              data-id="${property.id}"
              data-address="${escapeHtml(property.address)}"
              data-city="${escapeHtml(property.city)}"
              data-state="${escapeHtml(property.state)}"
              data-zip_code="${escapeHtml(property.zip_code)}"
              data-rent_amount="${escapeHtml(property.rent_amount)}"
              data-number_of_bedrooms="${escapeHtml(property.number_of_bedrooms)}"
              data-number_of_bathrooms="${escapeHtml(property.number_of_bathrooms)}"
              data-is_available="${property.is_available}"
            >
              <i class="fa-solid fa-pen"></i>
            </button>
            <button
              class="btn-delete"
              data-action="delete"
              data-id="${property.id}"
            >
              <i class="fa-solid fa-trash"></i>
            </button>
          </div>
        </div>
      `
    )
    .join("");
}

addPropertyBtn.addEventListener("click", () => openPropertyModal());
closeModalBtn.addEventListener("click", () => closePropertyModal());
cancelDeleteBtn.addEventListener("click", () => closeDeleteConfirmModal());
confirmDeleteBtn.addEventListener("click", () => {
  if (propertyToDeleteId) {
    deleteProperty(propertyToDeleteId);
    closeDeleteConfirmModal();
  }
});

function openPropertyModal(property = null) {
  propertyModal.style.display = "flex";
  if (property) {
    modalTitle.textContent = "Edit Property";
    document.getElementById("address").value = property.address;
    document.getElementById("city").value = property.city;
    document.getElementById("state").value = property.state;
    document.getElementById("zip_code").value = property.zip_code;
    document.getElementById("rent_amount").value = property.rent_amount;
    document.getElementById("number_of_bedrooms").value = property.number_of_bedrooms;
    document.getElementById("number_of_bathrooms").value = property.number_of_bathrooms;
    [...document.getElementsByName("is_available")].forEach(
      (r) => (r.checked = r.value === property.is_available.toString())
    );
    editPropertyId = property.id;
  } else {
    modalTitle.textContent = "Add New Property";
    propertyForm.reset();
    editPropertyId = null;
  }
}

function closePropertyModal() {
  propertyModal.style.display = "none";
  editPropertyId = null;
}

function openDeleteConfirmModal(propertyId) {
  propertyToDeleteId = propertyId;
  deleteConfirmModal.style.display = "flex";
}

function closeDeleteConfirmModal() {
  deleteConfirmModal.style.display = "none";
  propertyToDeleteId = null;
}

propertyForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const propertyData = {
    id: editPropertyId || crypto.randomUUID(),
    address: propertyForm.address.value,
    city: propertyForm.city.value,
    state: propertyForm.state.value,
    zip_code: propertyForm.zip_code.value,
    rent_amount: parseFloat(propertyForm.rent_amount.value),
    number_of_bedrooms: parseInt(propertyForm.number_of_bedrooms.value),
    number_of_bathrooms: parseFloat(propertyForm.number_of_bathrooms.value),
    is_available: propertyForm.is_available.value === "true",
  };

  try {
    if (editPropertyId) {
      await ApiService.put(`/properties/${editPropertyId}`, propertyData);
    } else {
      await ApiService.post("/properties/", propertyData);
    }
    closePropertyModal();
    loadProperties();
  } catch (error) {
    console.error("Error saving property:", error);
  }
});

async function deleteProperty(id) {
  try {
    await ApiService.delete(`/properties/${id}`);
    loadProperties();
  } catch (error) {
    console.error("Error deleting property:", error);
  }
}

window.onclick = function (event) {
  if (event.target === propertyModal || event.target === deleteConfirmModal) {
    closePropertyModal();
    closeDeleteConfirmModal();
  }
};

function escapeHtml(str = "") {
  return String(str)
    .replaceAll("&", "&")
    .replaceAll("<", "<")
    .replaceAll(">", ">");
}

propertyList.addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const action = btn.dataset.action;
  const id = btn.dataset.id;

  if (action === "edit") {
    const data = {
      id: btn.dataset.id || "",
      address: btn.dataset.address || "",
      city: btn.dataset.city || "",
      state: btn.dataset.state || "",
      zip_code: btn.dataset.zip_code || "",
      rent_amount: parseFloat(btn.dataset.rent_amount) || 0,
      number_of_bedrooms: parseInt(btn.dataset.number_of_bedrooms) || 0,
      number_of_bathrooms: parseFloat(btn.dataset.number_of_bathrooms) || 0,
      is_available: btn.dataset.is_available === "true",
    };
    openPropertyModal(data);
  } else if (action === "delete") {
    openDeleteConfirmModal(id);
  }
});

document.addEventListener("DOMContentLoaded", () => {
    // Populate form with existing data
    fetchDashboardDataForSettings();

    document.getElementById('set-pic').addEventListener('input', updatePreview);
    document.getElementById('settingsForm').addEventListener('submit', handleSettingsSave);
});

async function fetchDashboardDataForSettings() {
    const token = localStorage.getItem('agrointel_token');
    if (!token) return;

    try {
        const response = await fetch('/api/dashboard-data', {
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (response.ok) {
            const data = await response.json();
            document.getElementById('set-name').value = data.user.name || '';
            document.getElementById('set-location').value = data.user.location || '';
            document.getElementById('set-soil').value = data.user.soil_type || 'Loamy';
            // We can't set value of file input, so we just set a custom attribute for tracking
            if (data.user.profile_pic) {
                document.getElementById('set-pic').setAttribute('data-existing-pic', data.user.profile_pic);
            }

            updatePreview();
        }
    } catch (err) {
        console.error("Failed to fetch settings data:", err);
    }
}

function updatePreview() {
    const picInput = document.getElementById('set-pic');
    const existingPic = picInput.getAttribute('data-existing-pic');
    const previewImg = document.getElementById('settingsPicPreview');
    const previewIcon = document.getElementById('settingsIconPreview');

    const updateUI = (src) => {
        previewImg.src = src;
        previewImg.style.display = 'block';
        previewIcon.style.display = 'none';

        const topImg = document.getElementById('userProfilePic');
        const topIcon = document.getElementById('userProfileIcon');
        if (topImg) {
            topImg.src = src;
            topImg.style.display = 'block';
            topIcon.style.display = 'none';
        }
    };

    if (picInput.files && picInput.files[0]) {
        const reader = new FileReader();
        reader.onload = function (e) {
            updateUI(e.target.result);
        };
        reader.readAsDataURL(picInput.files[0]);
    } else if (existingPic) {
        updateUI(existingPic);
    } else {
        previewImg.style.display = 'none';
        previewIcon.style.display = 'block';
    }
}

async function handleSettingsSave(e) {
    e.preventDefault();
    const token = localStorage.getItem('agrointel_token');

    const name = document.getElementById('set-name').value;
    const location = document.getElementById('set-location').value;
    const soil_type = document.getElementById('set-soil').value;
    const picInput = document.getElementById('set-pic');

    const msg = document.getElementById('settingsMessage');
    const btn = document.getElementById('saveBtn');

    btn.disabled = true;
    btn.innerText = "Saving...";
    msg.innerText = "";

    const formData = new FormData();
    formData.append('name', name);
    formData.append('location', location);
    formData.append('soil_type', soil_type);
    if (picInput.files && picInput.files[0]) {
        formData.append('profile_pic', picInput.files[0]);
    }

    try {
        const response = await fetch('/api/settings/update', {
            method: 'PUT',
            headers: {
                'Authorization': `Bearer ${token}`
            },
            body: formData
        });

        const data = await response.json();

        if (response.ok) {
            msg.innerText = "Profile updated successfully!";
            msg.style.color = "var(--success-color)";

            // Update local storage user data
            let ldata = JSON.parse(localStorage.getItem('agrointel_user')) || {};
            ldata.name = name;
            localStorage.setItem('agrointel_user', JSON.stringify(ldata));

            // Also refresh Topbar Name
            const topName = document.getElementById('userName');
            if (topName) topName.innerText = name;
        } else {
            msg.innerText = "Error: " + data.message;
            msg.style.color = "var(--error-color)";
        }
    } catch (err) {
        msg.innerText = "Network Error.";
        msg.style.color = "var(--error-color)";
    } finally {
        btn.disabled = false;
        btn.innerText = "Save Changes";

        setTimeout(() => msg.innerText = "", 3000);
    }
}

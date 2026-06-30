<script>
  // Charger le modal Update
  function loadUpdateModal(pk) {
    fetch(`/customers/update/${pk}/`)  // Adaptez l'URL selon vos urls.py
      .then(response => response.text())
      .then(html => {
        const tempDiv = document.createElement('div');
        tempDiv.innerHTML = html;
        const modalContent = tempDiv.querySelector('.modal-box');
        if (modalContent) {
          document.getElementById('update_modal').innerHTML = modalContent.outerHTML;
          document.getElementById('update_modal').showModal();
        }
      });
  }

  // Charger le modal Delete
  function loadDeleteModal(pk) {
    fetch(`/customers/delete/${pk}/`)
      .then(response => response.text())
      .then(html => {
        const tempDiv = document.createElement('div');
        tempDiv.innerHTML = html;
        const modalContent = tempDiv.querySelector('.modal-box');
        if (modalContent) {
          document.getElementById('delete_modal').innerHTML = modalContent.outerHTML;
          document.getElementById('delete_modal').showModal();
        }
      });
  }

  // Preview image pour le formulaire create
  document.addEventListener('change', function(e) {
    if (e.target.type === 'file') {
      const preview = document.getElementById('preview');
      if (preview && e.target.files[0]) {
        preview.innerHTML = `<img src="${URL.createObjectURL(e.target.files[0])}" class="w-full h-full object-cover">`;
      }
    }
  });
</script>
  let deleteType = null; 
  let deleteId = null;
  

  function openDeleteModal(type, id) {
    deleteType = type;   // "materiels", "clients" ou "pannes"
    deleteId = id;
    document.getElementById("deleteModal").style.display = "flex";
  }

  function closeDeleteModal() {
    deleteType = null;
    deleteId = null;
    document.getElementById("deleteModal").style.display = "none";
  }

  function confirmDelete() {
    if (!deleteType || !deleteId) return;

    const csrftoken = document.querySelector('meta[name="csrf-token"]').getAttribute('content');

    fetch(`/panne/${deleteType}/${deleteId}/supprimer/`, {
      method: "POST",
      headers: {
        "X-CSRFToken": csrftoken,
        "Content-Type": "application/json",
      },
    })
    .then(response => response.json())
    .then(data => {
            if (data.success) {
                // fermer le modal
                closeDeleteModal();

                // rafraîchir la page pour mettre à jour la liste
                window.location.reload();
            } else {
                alert("Erreur lors de la suppression !");
                closeDeleteModal();
            }
        })
        .catch(err => {
            console.error(err);
            alert("Erreur réseau !");
            closeDeleteModal();
        });
  }
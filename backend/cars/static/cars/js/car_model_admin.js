document.addEventListener("DOMContentLoaded", function () {
    const checkbox = document.querySelector("#id_is_concept");
    const conceptYear = document.querySelector("#id_concept_year");

    const conceptYearRow = conceptYear.closest(".form-row");

    function updateConceptYear() {
        conceptYearRow.style.display = checkbox.checked ? "" : "none";
    }

    checkbox.addEventListener("change", updateConceptYear);

    updateConceptYear();
});
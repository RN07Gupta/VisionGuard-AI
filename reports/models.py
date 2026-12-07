from django.db import models


class AnalysisRecord(models.Model):
    DISEASE_CHOICES = [
        ("CNV", "Choroidal Neovascularization"),
        ("DME", "Diabetic Macular Edema"),
        ("DRUSEN", "Drusen"),
        ("NORMAL", "Normal"),
    ]

    patient = models.ForeignKey(
        "accounts.PatientProfile",
        on_delete=models.CASCADE,
        related_name="analysis_records",
    )

    predicted_class = models.CharField(
        max_length=20,
        choices=DISEASE_CHOICES,
    )

    confidence = models.FloatField(
        help_text="Model confidence stored as a decimal.",
    )

    probabilities = models.JSONField(
        default=dict,
        help_text="Model output scores for the four classes.",
    )

    image_quality = models.JSONField(
        default=dict,
        help_text="Image quality assessment results.",
    )

    gradcam_available = models.BooleanField(
        default=False,
    )

    # Persistent files belonging to this specific analysis.
    original_image = models.FileField(
        upload_to="visionguard/analyses/originals/",
        blank=True,
    )

    heatmap_image = models.FileField(
        upload_to="visionguard/analyses/heatmaps/",
        blank=True,
    )

    gradcam_overlay = models.FileField(
        upload_to="visionguard/analyses/overlays/",
        blank=True,
    )

    pdf_report = models.FileField(
        upload_to="visionguard/analyses/reports/",
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Analysis Record"
        verbose_name_plural = "Analysis Records"

    def __str__(self):
        return (
            f"{self.patient.full_name} - "
            f"{self.predicted_class} - "
            f"{self.created_at:%Y-%m-%d %H:%M}"
        )

    @property
    def confidence_percentage(self):
        return round(self.confidence * 100, 2)

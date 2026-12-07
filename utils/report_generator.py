from pathlib import Path
from datetime import datetime
from io import BytesIO
import textwrap

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader

from PIL import Image


# ============================================================
# PROJECT PATH
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

REPORTS_DIR = PROJECT_ROOT / "reports"

REPORTS_DIR.mkdir(
    exist_ok=True
)


# ============================================================
# PAGE SETTINGS
# ============================================================

PAGE_WIDTH, PAGE_HEIGHT = A4

LEFT_MARGIN = 45
RIGHT_MARGIN = 45
TOP_MARGIN = 45
BOTTOM_MARGIN = 45

CONTENT_WIDTH = (
    PAGE_WIDTH
    - LEFT_MARGIN
    - RIGHT_MARGIN
)


# ============================================================
# COLORS
# ============================================================

DARK = colors.HexColor(
    "#102A36"
)

TEAL = colors.HexColor(
    "#20B9AB"
)

LIGHT_TEAL = colors.HexColor(
    "#E8F7F4"
)

TEXT = colors.HexColor(
    "#33464D"
)

MUTED = colors.HexColor(
    "#617277"
)

BORDER = colors.HexColor(
    "#C9DCD8"
)

WHITE = colors.white


# ============================================================
# TEXT HELPERS
# ============================================================

def _safe_text(
    value,
    fallback="Not provided",
):
    """
    Convert a value into safe display text.
    """

    if value is None:
        return fallback

    value = str(value).strip()

    if not value:
        return fallback

    return value


def _safe_patient_value(
    patient,
    attribute,
    fallback="Not provided",
):
    """
    Safely retrieve a PatientProfile field.
    """

    if patient is None:
        return fallback

    try:

        value = getattr(
            patient,
            attribute,
            None,
        )

    except Exception:

        value = None

    return _safe_text(
        value,
        fallback,
    )


def _format_report_datetime():

    now = datetime.now()

    return (
        now.strftime("%d %B %Y"),
        now.strftime("%I:%M %p"),
    )


# ============================================================
# DRAWING HELPERS
# ============================================================

def _draw_header(
    pdf,
    title,
    subtitle=None,
):
    """
    Draw VisionGuard page header.
    """

    pdf.setFillColor(
        DARK
    )

    pdf.setFont(
        "Helvetica-Bold",
        18,
    )

    pdf.drawString(
        LEFT_MARGIN,
        PAGE_HEIGHT - 45,
        title,
    )

    if subtitle:

        pdf.setFillColor(
            TEAL
        )

        pdf.setFont(
            "Helvetica",
            9,
        )

        pdf.drawString(
            LEFT_MARGIN,
            PAGE_HEIGHT - 60,
            subtitle,
        )

    pdf.setStrokeColor(
        BORDER
    )

    pdf.line(
        LEFT_MARGIN,
        PAGE_HEIGHT - 72,
        PAGE_WIDTH - RIGHT_MARGIN,
        PAGE_HEIGHT - 72,
    )


def _draw_footer(
    pdf,
    page_number,
):
    """
    Draw footer on every page.
    """

    pdf.setStrokeColor(
        BORDER
    )

    pdf.line(
        LEFT_MARGIN,
        32,
        PAGE_WIDTH - RIGHT_MARGIN,
        32,
    )

    pdf.setFillColor(
        MUTED
    )

    pdf.setFont(
        "Helvetica",
        7,
    )

    pdf.drawString(
        LEFT_MARGIN,
        20,
        "VisionGuard AI — AI-assisted OCT retinal image analysis",
    )

    pdf.drawRightString(
        PAGE_WIDTH - RIGHT_MARGIN,
        20,
        f"Page {page_number}",
    )


def _draw_section_title(
    pdf,
    title,
    y,
):
    """
    Draw a section title.
    """

    pdf.setFillColor(
        DARK
    )

    pdf.setFont(
        "Helvetica-Bold",
        13,
    )

    pdf.drawString(
        LEFT_MARGIN,
        y,
        title,
    )

    return y - 22


def _draw_subtitle(
    pdf,
    title,
    y,
):
    """
    Draw subsection heading.
    """

    pdf.setFillColor(
        TEAL
    )

    pdf.setFont(
        "Helvetica-Bold",
        10,
    )

    pdf.drawString(
        LEFT_MARGIN,
        y,
        title,
    )

    return y - 17


def _draw_paragraph(
    pdf,
    text,
    y,
    font_size=9,
    leading=13,
    max_chars=95,
):
    """
    Draw wrapped paragraph text.

    Returns updated Y coordinate.
    """

    if text is None:
        return y

    text = str(text)

    pdf.setFillColor(
        TEXT
    )

    pdf.setFont(
        "Helvetica",
        font_size,
    )

    lines = []

    for paragraph in text.split("\n"):

        wrapped = textwrap.wrap(
            paragraph,
            width=max_chars,
            break_long_words=False,
            break_on_hyphens=False,
        )

        if wrapped:

            lines.extend(
                wrapped
            )

        else:

            lines.append("")

    for line in lines:

        pdf.drawString(
            LEFT_MARGIN,
            y,
            line,
        )

        y -= leading

    return y - 4


def _draw_bullet_list(
    pdf,
    items,
    y,
):
    """
    Draw bullet list.
    """

    for item in items:

        item = str(item)

        wrapped = textwrap.wrap(
            item,
            width=88,
            break_long_words=False,
            break_on_hyphens=False,
        )

        if not wrapped:
            continue

        pdf.setFillColor(
            TEAL
        )

        pdf.setFont(
            "Helvetica-Bold",
            9,
        )

        pdf.drawString(
            LEFT_MARGIN,
            y,
            "•",
        )

        pdf.setFillColor(
            TEXT
        )

        pdf.setFont(
            "Helvetica",
            9,
        )

        pdf.drawString(
            LEFT_MARGIN + 12,
            y,
            wrapped[0],
        )

        y -= 13

        for line in wrapped[1:]:

            pdf.drawString(
                LEFT_MARGIN + 12,
                y,
                line,
            )

            y -= 13

        y -= 3

    return y


def _draw_key_value_table(
    pdf,
    rows,
    y,
    label_width=155,
):
    """
    Draw a simple two-column information table.
    """

    row_height = 23

    for label, value in rows:

        if y < BOTTOM_MARGIN + 55:

            return y, True

        pdf.setFillColor(
            LIGHT_TEAL
        )

        pdf.rect(
            LEFT_MARGIN,
            y - row_height + 4,
            label_width,
            row_height,
            fill=1,
            stroke=0,
        )

        pdf.setStrokeColor(
            BORDER
        )

        pdf.rect(
            LEFT_MARGIN,
            y - row_height + 4,
            CONTENT_WIDTH,
            row_height,
            fill=0,
            stroke=1,
        )

        pdf.setFillColor(
            DARK
        )

        pdf.setFont(
            "Helvetica-Bold",
            8,
        )

        pdf.drawString(
            LEFT_MARGIN + 7,
            y - 10,
            str(label),
        )

        pdf.setFillColor(
            TEXT
        )

        pdf.setFont(
            "Helvetica",
            8,
        )

        value_text = _safe_text(
            value
        )

        pdf.drawString(
            LEFT_MARGIN + label_width + 7,
            y - 10,
            value_text[:70],
        )

        y -= row_height

    return y, False


def _draw_image(
    pdf,
    image,
    x,
    y_top,
    max_width,
    max_height,
):
    """
    Draw a PIL image while preserving aspect ratio.

    Returns the new Y coordinate.
    """

    if image is None:
        return y_top

    try:

        if not isinstance(
            image,
            Image.Image,
        ):

            return y_top

        image = image.convert(
            "RGB"
        )

        buffer = BytesIO()

        image.save(
            buffer,
            format="PNG",
        )

        buffer.seek(0)

        image_reader = ImageReader(
            buffer
        )

        image_width, image_height = (
            image.size
        )

        if image_width <= 0:
            return y_top

        if image_height <= 0:
            return y_top

        scale = min(
            max_width / image_width,
            max_height / image_height,
        )

        draw_width = (
            image_width * scale
        )

        draw_height = (
            image_height * scale
        )

        x_position = (
            x
            + (
                max_width
                - draw_width
            )
            / 2
        )

        y_position = (
            y_top
            - draw_height
        )

        pdf.drawImage(
            image_reader,
            x_position,
            y_position,
            width=draw_width,
            height=draw_height,
            preserveAspectRatio=True,
            mask="auto",
        )

        return (
            y_position - 15
        )

    except Exception:

        return y_top


def _new_page(
    pdf,
    page_number,
    title="VisionGuard AI",
):
    """
    Finish the current page and start a new one.
    """

    _draw_footer(
        pdf,
        page_number,
    )

    pdf.showPage()

    page_number += 1

    _draw_header(
        pdf,
        title,
    )

    return (
        page_number,
        PAGE_HEIGHT - 95,
    )


# ============================================================
# DISEASE INFORMATION
# ============================================================

def _disease_information(
    predicted_class,
):
    """
    Patient-facing general educational information.

    This is not an individualized diagnosis or treatment plan.
    """

    information = {

        "CNV": {

            "name":
                "CNV — Choroidal Neovascularization",

            "what":
                (
                    "CNV refers to abnormal blood-vessel growth "
                    "beneath or within the retina. These vessels "
                    "can leak fluid or blood and may affect the "
                    "central retina and vision."
                ),

            "course":
                (
                    "CNV can occur in association with retinal "
                    "conditions such as neovascular age-related "
                    "macular degeneration. Its course varies "
                    "between individuals and requires professional "
                    "eye evaluation."
                ),

            "symptoms":
                (
                    "Possible symptoms include blurred or distorted "
                    "central vision, difficulty reading, changes "
                    "in straight lines, or a central visual "
                    "disturbance."
                ),

            "management":
                (
                    "Management depends on the underlying cause "
                    "and clinical findings. Eye-care professionals "
                    "may use retinal imaging and, when appropriate, "
                    "treatments such as intravitreal anti-VEGF "
                    "therapy."
                ),

            "do":
                (
                    "Arrange evaluation by an ophthalmologist or "
                    "qualified eye-care professional, particularly "
                    "if vision has changed or become distorted."
                ),

            "avoid":
                (
                    "Do not interpret the AI result as a confirmed "
                    "diagnosis and do not start, stop, or change "
                    "treatment based only on this report."
                ),

            "next":
                (
                    "Discuss the OCT findings with an eye-care "
                    "professional. Additional examination or "
                    "retinal imaging may be recommended."
                ),
        },

        "DME": {

            "name":
                "DME — Diabetic Macular Edema",

            "what":
                (
                    "Diabetic macular edema is swelling involving "
                    "the macula that can occur in people with "
                    "diabetic retinopathy. Leakage from damaged "
                    "retinal blood vessels can contribute to "
                    "fluid accumulation."
                ),

            "course":
                (
                    "The course varies between individuals. "
                    "Management of diabetes and other systemic "
                    "risk factors, together with regular eye "
                    "examinations, can be important components "
                    "of clinical care."
                ),

            "symptoms":
                (
                    "Vision may become blurred or distorted. "
                    "Symptoms vary, and retinal disease may "
                    "require examination and imaging to identify."
                ),

            "management":
                (
                    "Depending on clinical findings, management "
                    "may include systemic risk-factor control, "
                    "retinal monitoring, and treatments such as "
                    "anti-VEGF injections, corticosteroid treatment "
                    "or laser treatment when clinically appropriate."
                ),

            "do":
                (
                    "Maintain appropriate medical and eye-care "
                    "follow-up if you have diabetes and discuss "
                    "retinal findings with your healthcare team."
                ),

            "avoid":
                (
                    "Do not change diabetes medication or eye "
                    "treatment based only on this AI report."
                ),

            "next":
                (
                    "Discuss the result with an ophthalmologist "
                    "or retina specialist and follow the recommended "
                    "diabetic eye-screening schedule."
                ),
        },

        "DRUSEN": {

            "name":
                "DRUSEN — Retinal Drusen",

            "what":
                (
                    "Drusen are deposits that can develop beneath "
                    "the retina. Some drusen can occur with normal "
                    "aging, while particular patterns, sizes and "
                    "numbers can be associated with age-related "
                    "macular degeneration."
                ),

            "course":
                (
                    "The significance of drusen depends on their "
                    "appearance, size, number, location and other "
                    "retinal findings. Some people remain stable "
                    "while others develop additional retinal changes."
                ),

            "symptoms":
                (
                    "Early retinal changes may cause few or no "
                    "symptoms. Distortion or changes in central "
                    "vision should be evaluated professionally."
                ),

            "management":
                (
                    "Management depends on the overall retinal "
                    "picture and risk profile. Regular eye "
                    "examinations and retinal imaging may be "
                    "recommended."
                ),

            "do":
                (
                    "Attend recommended eye examinations and "
                    "report new or changing visual symptoms promptly."
                ),

            "avoid":
                (
                    "Do not assume that this AI result alone "
                    "establishes the presence or absence of "
                    "age-related macular degeneration."
                ),

            "next":
                (
                    "Discuss the finding with an eye-care "
                    "professional who can interpret the OCT "
                    "together with examination findings and "
                    "medical history."
                ),
        },

        "NORMAL": {

            "name":
                "NORMAL — No Target Class Detected",

            "what":
                (
                    "The model classified the uploaded OCT image "
                    "into the NORMAL class among the four classes "
                    "used by VisionGuard AI: CNV, DME, DRUSEN and "
                    "NORMAL."
                ),

            "course":
                (
                    "A NORMAL model classification does not "
                    "predict future eye health and does not "
                    "establish that the retina is free of every "
                    "possible eye condition."
                ),

            "symptoms":
                (
                    "If you experience blurred vision, distortion, "
                    "flashes, floaters, pain, loss of vision or "
                    "other concerning symptoms, seek professional "
                    "evaluation even if the AI result is NORMAL."
                ),

            "management":
                (
                    "Routine eye care should be based on age, "
                    "medical history, risk factors, symptoms and "
                    "recommendations from an eye-care professional."
                ),

            "do":
                (
                    "Continue appropriate routine eye examinations "
                    "and monitor changes in vision."
                ),

            "avoid":
                (
                    "Do not interpret a NORMAL AI classification "
                    "as a guarantee that no eye disease is present."
                ),

            "next":
                (
                    "Continue appropriate eye-care follow-up and "
                    "seek professional assessment if symptoms "
                    "develop or change."
                ),
        },
    }

    return information.get(
        predicted_class,
        information["NORMAL"],
    )


# ============================================================
# MAIN PDF GENERATOR
# ============================================================

def generate_pdf_report(
    predicted_class,
    model_score,
    probabilities,
    quality,
    original_image=None,
    heatmap_image=None,
    overlay_image=None,
    patient=None,
    gradcam_image=None, 
    output_path=None,
):
    """
    Generate the complete VisionGuard AI PDF report.

    This version intentionally does NOT use
    reportlab.lib.platypus.

    It uses ReportLab's pdfgen canvas directly.

    Backward compatibility:
    gradcam_image is accepted and is used as the
    overlay image when overlay_image is not supplied.
    """

    # --------------------------------------------------------
    # BACKWARD COMPATIBILITY
    # --------------------------------------------------------

    if (
        overlay_image is None
        and gradcam_image is not None
    ):

        overlay_image = gradcam_image

    # --------------------------------------------------------
    # OUTPUT PATH
    # --------------------------------------------------------

    # report_path = (
    #     REPORTS_DIR
    #     / "visionguard_report.pdf"
    # )
    
    report_path = Path(
    output_path
    ) if output_path else (
        REPORTS_DIR / "visionguard_report.pdf"
    )

    report_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    # --------------------------------------------------------
    # PATIENT INFORMATION
    # --------------------------------------------------------

    patient_name = _safe_patient_value(
        patient,
        "full_name",
    )

    patient_age = _safe_patient_value(
        patient,
        "age",
    )

    patient_gender = _safe_patient_value(
        patient,
        "gender",
    )

    patient_contact = _safe_patient_value(
        patient,
        "contact_number",
    )

    patient_email = "Not provided"

    if patient is not None:

        try:

            patient_email = _safe_text(
                patient.user.email,
                "Not provided",
            )

        except Exception:

            patient_email = "Not provided"

    # --------------------------------------------------------
    # DATE / TIME
    # --------------------------------------------------------

    report_date, report_time = (
        _format_report_datetime()
    )

    # --------------------------------------------------------
    # DISEASE INFORMATION
    # --------------------------------------------------------

    disease = _disease_information(
        predicted_class
    )

    # --------------------------------------------------------
    # CREATE PDF
    # --------------------------------------------------------

    pdf = canvas.Canvas(
        str(report_path),
        pagesize=A4,
    )

    pdf.setTitle(
        "VisionGuard AI OCT Retinal Image Analysis Report"
    )

    pdf.setAuthor(
        "VisionGuard AI"
    )

    page_number = 1

    _draw_header(
        pdf,
        "VisionGuard AI",
        "OCT Retinal Image Analysis Report",
    )

    y = PAGE_HEIGHT - 95

    # ========================================================
    # PAGE 1 — PATIENT INFORMATION
    # ========================================================

    y = _draw_section_title(
        pdf,
        "Patient Information",
        y,
    )

    patient_rows = [

        (
            "Patient Name",
            patient_name,
        ),

        (
            "Email",
            patient_email,
        ),

        (
            "Age",
            patient_age,
        ),

        (
            "Gender",
            patient_gender,
        ),

        (
            "Contact",
            patient_contact,
        ),

        (
            "Report Date",
            report_date,
        ),

        (
            "Report Time",
            report_time,
        ),
    ]

    y, _ = _draw_key_value_table(
        pdf,
        patient_rows,
        y,
    )

    y -= 18

    # ========================================================
    # PREDICTION
    # ========================================================

    y = _draw_section_title(
        pdf,
        "Prediction Result",
        y,
    )

    try:

        score_percentage = (
            float(model_score)
            * 100
        )

    except Exception:

        score_percentage = 0.0

    prediction_rows = [

        (
            "Predicted Class",
            _safe_text(
                predicted_class
            ),
        ),

        (
            "Model Score",
            f"{score_percentage:.2f}%",
        ),

    ]

    y, _ = _draw_key_value_table(
        pdf,
        prediction_rows,
        y,
    )

    y -= 12

    y = _draw_paragraph(
        pdf,
        (
            "Important: the model score represents the "
            "model output for this image. It should not "
            "be interpreted as a clinical probability, "
            "disease severity score, prognosis, or guarantee "
            "of diagnosis."
        ),
        y,
        font_size=8,
        leading=12,
        max_chars=100,
    )

    # ========================================================
    # PROBABILITY DISTRIBUTION
    # ========================================================

    y -= 5

    y = _draw_section_title(
        pdf,
        "Four-Class Prediction Scores",
        y,
    )

    class_order = [
        "CNV",
        "DME",
        "DRUSEN",
        "NORMAL",
    ]

    if isinstance(
        probabilities,
        dict,
    ):

        for class_name in class_order:

            probability = probabilities.get(
                class_name,
                0,
            )

            try:

                percentage = (
                    float(probability)
                    * 100
                )

            except Exception:

                percentage = 0.0

            pdf.setFillColor(
                LIGHT_TEAL
            )

            pdf.rect(
                LEFT_MARGIN,
                y - 14,
                CONTENT_WIDTH,
                18,
                fill=1,
                stroke=0,
            )

            pdf.setFillColor(
                DARK
            )

            pdf.setFont(
                "Helvetica-Bold",
                8,
            )

            pdf.drawString(
                LEFT_MARGIN + 7,
                y - 8,
                class_name,
            )

            pdf.setFillColor(
                TEXT
            )

            pdf.setFont(
                "Helvetica",
                8,
            )

            pdf.drawRightString(
                PAGE_WIDTH - RIGHT_MARGIN - 7,
                y - 8,
                f"{percentage:.2f}%",
            )

            y -= 21

    # ========================================================
    # IMAGE QUALITY
    # ========================================================

    y -= 8

    y = _draw_section_title(
        pdf,
        "Image Quality Assessment",
        y,
    )

    if isinstance(
        quality,
        dict,
    ):

        quality_status = _safe_text(
            quality.get(
                "quality_status"
            )
        )

        width = quality.get(
            "width",
            "—",
        )

        height = quality.get(
            "height",
            "—",
        )

        brightness = quality.get(
            "brightness",
            "—",
        )

        contrast = quality.get(
            "contrast",
            "—",
        )

        sharpness = quality.get(
            "sharpness",
            "—",
        )

        quality_rows = [

            (
                "Overall Quality",
                quality_status,
            ),

            (
                "Resolution",
                f"{width} × {height}",
            ),

            (
                "Brightness",
                str(brightness),
            ),

            (
                "Contrast",
                str(contrast),
            ),

            (
                "Sharpness",
                str(sharpness),
            ),
        ]

        y, _ = _draw_key_value_table(
            pdf,
            quality_rows,
            y,
        )

        passed = quality.get(
            "passed_checks",
            "—",
        )

        total = quality.get(
            "total_checks",
            "—",
        )

        y -= 8

        y = _draw_paragraph(
            pdf,
            (
                f"Quality checks passed: "
                f"{passed} / {total}."
            ),
            y,
            font_size=8,
            leading=12,
        )

    else:

        y = _draw_paragraph(
            pdf,
            "Image quality information was not available.",
            y,
        )

    # ========================================================
    # ORIGINAL OCT IMAGE
    # ========================================================

    page_number, y = _new_page(
        pdf,
        page_number,
    )

    y = _draw_section_title(
        pdf,
        "Uploaded OCT Image",
        y,
    )

    y = _draw_paragraph(
        pdf,
        (
            "The following image is the OCT image supplied "
            "for this VisionGuard AI analysis."
        ),
        y,
        font_size=8,
        leading=12,
    )

    if original_image is not None:

        y = _draw_image(
            pdf,
            original_image,
            LEFT_MARGIN,
            y - 5,
            CONTENT_WIDTH,
            430,
        )

    else:

        y = _draw_paragraph(
            pdf,
            "The original OCT image was not available.",
            y,
        )

    # ========================================================
    # GRAD-CAM
    # ========================================================

    page_number, y = _new_page(
        pdf,
        page_number,
    )

    y = _draw_section_title(
        pdf,
        "Explainable AI — Grad-CAM",
        y,
    )

    y = _draw_paragraph(
        pdf,
        (
            "Grad-CAM provides a visual representation of "
            "image regions that contributed to the model's "
            "prediction. It is an explanation of model "
            "behavior and should not be interpreted as a "
            "clinical diagnosis or precise map of disease."
        ),
        y,
        font_size=8.5,
        leading=12,
        max_chars=100,
    )

    # --------------------------------------------------------
    # HEATMAP
    # --------------------------------------------------------

    y -= 5

    y = _draw_subtitle(
        pdf,
        "Grad-CAM Heatmap",
        y,
    )

    if heatmap_image is not None:

        y = _draw_image(
            pdf,
            heatmap_image,
            LEFT_MARGIN,
            y,
            CONTENT_WIDTH,
            300,
        )

    else:

        y = _draw_paragraph(
            pdf,
            "Grad-CAM heatmap was not available for this report.",
            y,
        )

    # --------------------------------------------------------
    # OVERLAY
    # --------------------------------------------------------

    if y < 250:

        page_number, y = _new_page(
            pdf,
            page_number,
        )

    y = _draw_subtitle(
        pdf,
        "OCT + Grad-CAM Overlay",
        y,
    )

    if overlay_image is not None:

        y = _draw_image(
            pdf,
            overlay_image,
            LEFT_MARGIN,
            y,
            CONTENT_WIDTH,
            330,
        )

    else:

        y = _draw_paragraph(
            pdf,
            "Grad-CAM overlay was not available for this report.",
            y,
        )

    # ========================================================
    # DISEASE INFORMATION
    # ========================================================

    page_number, y = _new_page(
        pdf,
        page_number,
    )

    y = _draw_section_title(
        pdf,
        disease["name"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "What this condition means",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["what"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "Possible course and progression",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["course"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "Possible symptoms",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["symptoms"],
        y,
    )

    # ========================================================
    # MANAGEMENT
    # ========================================================

    y = _draw_subtitle(
        pdf,
        "General Management Information",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["management"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "What you can do",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["do"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "What you should avoid",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["avoid"],
        y,
    )

    y = _draw_subtitle(
        pdf,
        "Recommended next steps",
        y,
    )

    y = _draw_paragraph(
        pdf,
        disease["next"],
        y,
    )

    # ========================================================
    # QUESTIONS FOR PROFESSIONAL
    # ========================================================

    if y < 180:

        page_number, y = _new_page(
            pdf,
            page_number,
        )

    y = _draw_section_title(
        pdf,
        "Questions to Discuss With Your Eye-Care Professional",
        y,
    )

    questions = [

        "What does this OCT finding mean in my clinical context?",

        "Does the OCT require additional retinal imaging or examination?",

        "Could another condition explain the observed finding?",

        "How often should my eyes be monitored?",

        "Are treatment or monitoring options appropriate for my situation?",

        "What changes in vision should prompt earlier evaluation?",
    ]

    y = _draw_bullet_list(
        pdf,
        questions,
        y,
    )

    # ========================================================
    # WHEN TO SEEK CARE
    # ========================================================

    y = _draw_subtitle(
        pdf,
        "When to Seek Prompt Eye Care",
        y,
    )

    y = _draw_paragraph(
        pdf,
        (
            "Seek prompt professional evaluation if you "
            "experience sudden or significant changes in "
            "vision, a new area of vision loss, substantial "
            "visual distortion, or other concerning visual "
            "symptoms. Sudden severe visual changes should "
            "not be ignored because an AI screening result "
            "cannot evaluate every cause of visual symptoms."
        ),
        y,
        font_size=8.5,
        leading=12,
        max_chars=100,
    )

    # ========================================================
    # METHODOLOGY
    # ========================================================

    page_number, y = _new_page(
        pdf,
        page_number,
    )

    y = _draw_section_title(
        pdf,
        "VisionGuard AI Methodology",
        y,
    )

    methodology = [

        (
            "Input: Retinal OCT image supplied by the patient "
            "through the VisionGuard AI interface."
        ),

        (
            "Preprocessing: The image is converted to RGB "
            "and resized to 224 × 224 pixels for model input."
        ),

        (
            "Model: EfficientNetB0-based deep learning "
            "classification model."
        ),

        (
            "Output classes: CNV, DME, DRUSEN and NORMAL."
        ),

        (
            "Image quality: Resolution, brightness, contrast "
            "and sharpness are assessed."
        ),

        (
            "Explainability: Grad-CAM provides a visualization "
            "of regions associated with the model output."
        ),
    ]

    y = _draw_bullet_list(
        pdf,
        methodology,
        y,
    )

    # ========================================================
    # LIMITATIONS
    # ========================================================

    y = _draw_section_title(
        pdf,
        "AI Limitations",
        y,
    )

    limitations = [

        (
            "The model output depends on the quality and "
            "characteristics of the supplied image."
        ),

        (
            "The four-class classification system does not "
            "represent every possible retinal or eye condition."
        ),

        (
            "A model score is not equivalent to a clinical "
            "diagnostic probability."
        ),

        (
            "Grad-CAM highlights areas associated with model "
            "behavior; it does not establish that those areas "
            "contain disease."
        ),

        (
            "A NORMAL classification does not guarantee that "
            "all eye conditions are absent."
        ),

        (
            "The system cannot replace medical history, "
            "clinical examination, specialist interpretation "
            "or other diagnostic tests."
        ),
    ]

    y = _draw_bullet_list(
        pdf,
        limitations,
        y,
    )

    # ========================================================
    # DISCLAIMER
    # ========================================================

    if y < 190:

        page_number, y = _new_page(
            pdf,
            page_number,
        )

    y = _draw_section_title(
        pdf,
        "Medical Disclaimer",
        y,
    )

    y = _draw_paragraph(
        pdf,
        (
            "VisionGuard AI is an AI-assisted screening, "
            "educational and research project. The "
            "classification, model score, image-quality "
            "assessment and Grad-CAM visualization in this "
            "report are generated by software and should "
            "not be interpreted as a confirmed medical "
            "diagnosis, prognosis or individualized treatment "
            "recommendation. This report does not replace "
            "examination or advice from a qualified healthcare "
            "professional."
        ),
        y,
        font_size=8.5,
        leading=12,
        max_chars=100,
    )

    # ========================================================
    # EDUCATIONAL REFERENCES
    # ========================================================

    y = _draw_section_title(
        pdf,
        "Educational References",
        y,
    )

    references = [

        (
            "National Eye Institute — "
            "Age-Related Macular Degeneration"
        ),

        (
            "National Eye Institute — "
            "Diabetic Retinopathy"
        ),

        (
            "National Eye Institute — "
            "Macular Edema"
        ),

        (
            "American Academy of Ophthalmology / EyeWiki — "
            "Diabetic Macular Edema"
        ),
    ]

    y = _draw_bullet_list(
        pdf,
        references,
        y,
    )

    # ========================================================
    # FINAL MESSAGE
    # ========================================================

    if y < 80:

        page_number, y = _new_page(
            pdf,
            page_number,
        )

    y -= 5

    pdf.setFillColor(
        TEAL
    )

    pdf.setFont(
        "Helvetica-Bold",
        10,
    )

    pdf.drawString(
        LEFT_MARGIN,
        y,
        "VisionGuard AI",
    )

    y -= 17

    y = _draw_paragraph(
        pdf,
        (
            "AI-Powered Retinal OCT Image Analysis — "
            "screening-support and educational prototype."
        ),
        y,
        font_size=8,
        leading=11,
    )

    # ========================================================
    # FINALIZE PDF
    # ========================================================

    _draw_footer(
        pdf,
        page_number,
    )

    pdf.save()

    return report_path
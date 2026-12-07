
import json
from pathlib import Path


# ============================================================
# PROJECT PATH
# ============================================================

PROJECT_ROOT = (
    Path(__file__).resolve().parent.parent
)


# ============================================================
# DATA FILE
# ============================================================

DISEASE_INFO_PATH = (
    PROJECT_ROOT
    / "data"
    / "disease_information.json"
)


# ============================================================
# LOAD DISEASE INFORMATION
# ============================================================

def load_disease_information():
    """
    Load disease information from JSON.

    Returns
    -------
    dict
        Disease information.
    """

    if not DISEASE_INFO_PATH.exists():

        raise FileNotFoundError(
            f"Disease information file not found:\n"
            f"{DISEASE_INFO_PATH}"
        )

    with open(
        DISEASE_INFO_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        data = json.load(
            file
        )

    return data


# ============================================================
# GET INFORMATION FOR ONE CLASS
# ============================================================

def get_disease_info(
    class_name
):
    """
    Get information for a specific
    disease class.

    Parameters
    ----------
    class_name : str

    Returns
    -------
    dict
    """

    data = load_disease_information()

    class_name = class_name.upper()

    if class_name not in data:

        raise ValueError(
            f"Unknown disease class: "
            f"{class_name}"
        )

    return data[class_name]


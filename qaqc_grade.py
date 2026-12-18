def clean_grade(raw):
    """Convert one raw lab value to a number, with a QA/QC flag."""
    value = raw.strip().replace(",", ".")      # remove spaces, fix decimal comma
    if value.startswith("<"):
        detection_limit = float(value[1:])     # text after "<"
        return detection_limit / 2, "BDL"
    elif value.startswith(">"):
        return None, "RE-ASSAY"
    elif value in ["N/A", "NS", "IS", ""]:
        return None, "MISSING"
    else:
        return float(value), "OK"


grades = ["0.52", "1.8", "<0.005", "N/A", "3.21", ">10", "0,85"]

for raw in grades:
    cleaned, flag = clean_grade(raw)
    print(raw, "->", cleaned, flag)

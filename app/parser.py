import re

def extract_errors(file_path):
    error = []
    log_header = re.compile(r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}")
    capturing_error = False

    with open(file_path, "r", encoding="utf-8") as log:
        for row in log:
            if "ERROR" in row:
                error.append(row)
                capturing_error = True
            elif capturing_error:
                if bool(log_header.match(row)):
                    capturing_error = False
                else:
                    error.append(row)

    return error

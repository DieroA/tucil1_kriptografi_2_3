import os

# CONFIG
CYPHERTEXT_FILE = "cyphertext_playfair.txt"
FOLDER = f"playfair"

KEYS = {
    # PASTI
    "TH": "AT", "TE": "AH", "TD": "AE", "TA": "AD",
    "HE": "TH", "HD": "TE", "HA": "TD", "HT": "TA",
    "ED": "HE", "EA": "HD", "ET": "HA", "EH": "HT",
    "DA": "ED", "DT": "EA", "DH": "ET", "DE": "EH",
    "AT": "DA", "AH": "DT", "AE": "DH", "AD": "DE",

    "FH": "RE", "RE": "FH", "HF": "ER", "ER": "HF", 

    "SI": "IN", "IS": "NI",
    "AP": "EN", "PA": "NE",
    "PR": "SF", "SF": "PR", "FS": "RP", "RP": "FS",
    "AS": "HN", "HN": "AS", "SA": "NH", "NH": "SA",
    "IA": "NT", "NT": "IA", "AI": "TN", "TN": "AI",
    "ST": "IH", "IH": "ST", "TS": "HI", "HI": "TS",
    "PS": "SI", "SP": "IS", "PI": "SN", "IP": "NS",
    "CK": "AN", "KC": "NA", "NK": "CN", "KN": "NC",
    "NC": "CA", "CN": "AC", 
    "NR": "SC", "SC": "NR", "RN": "CS", "CS": "RN",
    "HC": "AR", "AR": "HC", "CH": "RA", "RA": "CH",
    "AW": "EK", "WA": "KE", "EK": "AW", "KE": "WA",
    "PK": "NW", "NW": "PK", "KP": "WN", "WN": "KP",
    "KF": "WC", "WC": "KF", "FK": "CW", "CW": "FK",
    "PW": "FP", "WP": "PF", "WF": "PE", "FW": "EP",
    "PU": "SP", "UP": "PS", "PN": "SU", "NP": "US", 
    "UN": "PU", "NU": "UP", "UI": "PN", "IU": "NP",
    "US": "PI", "SU": "IP", 
    "PD": "UE", "UE": "PD", "DP": "EU", "EU": "DP",
    "ND": "UA", "UA": "ND", "DN": "AU", "AU": "DN",
    "ID": "UT", "UT": "ID", "DI": "TU", "TU": "DI",
    "SD": "UH", "UH": "SD", "DS": "HU", "HU": "DS",

    "AB": "DK", "DK": "AB", "BA": "KD", "KD": "BA",
    "BK": "WB", "KB": "BW", 
    "BE": "WD", "WD": "BE", "EB": "DW", "DW": "EB",
    "UW": "PB", "PB": "UW", "WU": "BP", "BP": "WU",
    "FC": "RO", "CF": "OR", "OC": "FO", "CO": "OF",
    "UO": "OD", "OU": "DO", "UB": "OU", "BU": "UO",
    "BO": "UD", "OB": "DU", 
    "DF": "EO", "EO": "DF", "FD": "OE", "OE": "FD",
    "BF": "WO", "WO": "BF", "FB": "OW", "OW": "FB",
    "UF": "PO", "PO": "UF", "FU": "OP", "OP": "FU",
    "NO": "UC", "UC": "NO", "ON": "CU", "CU": "ON", 
    "SO": "UR", "UR": "SO", "OS": "RU", "RU": "OS",
    "AO": "DC", "DC": "AO", "OA": "CD", "CD": "OA",
    "KO": "BC", "BC": "KO", "OK": "CB", "CB": "OK",
    "HO": "DR", "DR": "HO", "OH": "RD", "RD": "OH",
    "IE": "PT", "PT": "IE", "EI": "TP", "TP": "EI",
    "OF": "FR", "FO": "RF",
    "DY": "TO", "TO": "DY", "YD": "OT", "OT": "YD",
    "FR": "RY", "RF": "YR", "RO": "YF", "OR": "FY",
    "RY": "YC", "YR": "CY", "RC": "YO", "CR": "OY",
    "OY": "FC", "YO": "CF", "CY": "OC", "YC": "CO",
    "TF": "EY", "EY": "TF", "FT": "YE", "YE": "FT",
    "TO": "DY", "DY": "TO", "OT": "YD", "YD": "OT",
    "TC": "AY", "AY": "TC", "CT": "YA", "YA": "CT",
    "HY": "TR", "TR": "HY", "YH": "RT", "RT": "YH",
    "IF": "PY", "PY": "IF", "FI": "YP", "YP": "FI",
    "IO": "UY", "UY": "IO", "OI": "YU", "YU": "OI",
    "IC": "NY", "NY": "IC", "CI": "YN", "YN": "CI",
    "SY": "IR", "IR": "SY", "YS": "RI", "RI": "YS", 
    "OL": "YB", "YB": "OL", "LO": "BY", "BY": "LO",
    "LT": "IM", "TL": "MI",
    "IL": "YI", "LI": "IY", "IM": "YL", "MI": "LY",
    "IT": "YM", "TI": "MY", "LM": "IL", "ML": "LI",
    "LY": "IT", "YL": "TI", "MT": "LM", "TM": "ML",
    "MY": "LT", "YM": "TL", "TY": "MT", "MT": "TY",
    "IW": "PL", "PL": "IW", "WI": "LP", "LP": "WI",
    "IB": "UL", "UL": "IB", "BI": "LU", "LU": "BI",
    "IK": "NL", "NL": "IK", "KI": "LN", "LN": "KI",
    "NE": "PA", "PA": "NE", "EN": "AP", "AP": "EN",
    "YG": "RL", "RL": "YG", "GY": "LR", "LR": "GY",
    "GR": "SH", "RG": "HS", "UD": "OB", "DU": "BO",
    "SK": "NG", "NG": "SK", "KS": "GN", "GN": "KS",
    "FP": "EF", "PF": "FE", "VT": "ME", "TV": "EM",
    "EG": "HW", "HW": "EG", "GE": "WH", "WH": "GE",
    "DV": "EX", "EX": "DV", "VD": "XE", "XE": "VD",
    "CZ": "AK", "ZC": "AK",

    # SPEKULASI
}   

def to_bigrams(text):
    # Assume no spaces & newlines
    return [text[i:i+2] for i in range(0, len(text), 2)]

def main():
    # PREPROCESS
    with open(CYPHERTEXT_FILE, "r", encoding = "utf-8") as f:
        content = f.read()
    content = content.replace(" ", "").replace("\n", "")

    # SEPARATE INTO BIGRAMS
    bigrams = to_bigrams(content)
    mapped = [
        f"[{KEYS[bg]}]" if bg in KEYS else bg
        for bg in bigrams
    ]

    os.makedirs(FOLDER, exist_ok = True)
    with open(f"{FOLDER}/bigrams.txt", "w", encoding = "utf-8") as f:
        for i, bg in enumerate(mapped, start = 1):
            f.write(bg)
            if i % 5 == 0:
                f.write("\n")
            else:
                f.write(" ")

main()
    
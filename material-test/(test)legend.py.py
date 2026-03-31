import pdfplumber
import re
import json
from collections import defaultdict

def extract_pdf_data(pdf_path):
    with pdfplumber.open(pdf_path) as pdf:
        data = {
            "header": {},
            "line_items": [],
            "carton_totals": {},
            "total_delivery": ""
        }

        for page in pdf.pages:
            text = page.extract_text()
            tables = page.extract_tables()

            #Extract only the header from the first page
            if page. page_number == 1:
                data["header"] = {
                    "Date": re.search(r"Date:\s*(\d{2}/\d{2}/\d{4})", text).group(1),
                    "Delivery_Note_Number": re.search(r"Delivery Note Number:\s*(\d+)", text).group(1),
                    "Order": re.search(r"Order\s*(\d+)", text).group(1),
                    "Order_Customer": re.search(r"Order Customer\s*(\d+)", text).group(1),
                    "Customer": re.search(r"Name:\s*(.*?)(?=\n)", text).group(1).strip(),
                    "shipping": {
                        "campo_Loja": re.search(r"Shipping:\s*(LOJA\s+\w+)", text).group(1)
                    }
                }
            #Extract itens from tables
            for table in tables:
                headers = [cell.strip().lower() if cell else "" for cell in table[0]]
            
                if "carton number" in headers and "product" in headers:
                    for row in table[1: ]:
                        if len(row) >=4:
                            data["line_items"].append({
                                "Carton_Number": f"{row[0]} {row[1]}", #Combines code and suffix

                                "Product": row[2],
                                "Size": row[3],
                                "Qty": row[4]
                            })
        
            #Extract carton totals
            carton_matches = re.findall(r"Carton total\s+(\d+)\s+\(Carton Number:\s*([\d\s]+)\)", text)

            for total, carton in carton_matches:
                data["carton_totals"][carton.strip()] = total

                #Extract total delivery
                if not data["total_delivery"]:
                    total_match = re.search(r"Total Delivery\s+(\d+)", text)
                    if total_match:
                        data["total_delivery"] = total_match.group(1)

        return data
    
def generate_final_json(pdf_path):
    #First Step: Extract data from PDF
    raw_data = extract_pdf_data(pdf_path)

    #Second Step: Process data
    output = {
        "header": raw_data["header"],
        "lineas": raw_data["line_items"],
        "validation": {
            "carton_totals": [],
            "total_delivery_match": ""
        }
    }

    #Calculate total quantity to validation
    qty_sums = defaultdict(int)
    total_qty = 0

    for item in raw_data["line_items"]:
        carton = item["Carton_Number"]
        qty = int(item["Qty"])
        qty_sums[carton] += qty
        total_qty += qty

    #Validate cartons
    for carton, pdf_total in raw_data["carton_totals"].items():
        json_sum = qty_sums.get(carton, 0)

        output["validation"]["carton_totals"].append({
        "Carton_Number": carton,
        "PDF_Carton_Total": pdf_total,
        "JSON_Qty_Total": json_sum,
        "Status": "Match" if str(json_sum) == pdf_total else
        f"Mismatch: PDF {pdf_total} vs JSON {json_sum}"
        })

    #Validate total
    pdf_total = int(raw_data["total_delivery"])
    output["validation"]["total_delivery_match"] = (
        "Match" if total_qty == pdf_total else
        f"Mismatch: PDF {pdf_total} vs JSON {total_qty}"
    )
    
    return output

#Use #####
if __name__ == "__main__":
    #First step Process PDF
    final_data = generate_final_json("delivery_note.pdf")

    #Second step Save the Array in a JSON file ###
    with open("output.json", "w") as f:
        json.dump(final_data, f, indent=2)

    #Third step Show the result of the process
    print(json.dumps(final_data, indent=2))

#Use #####
#python legend.py
#Output

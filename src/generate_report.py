import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, Image, HRFlowable
)

# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

REPORT_DIR = os.path.join(BASE_DIR, "reports")
GRAPH_DIR = os.path.join(BASE_DIR, "outputs", "graphs")

os.makedirs(REPORT_DIR, exist_ok=True)

OUTPUT_FILE = os.path.join(
    REPORT_DIR,
    "Market_Basket_Analysis_Report.pdf"
)

PROJECT_TITLE = "Market Basket Analysis and Intelligent Product Recommendation System"
DOMAIN = "Machine Learning"

# --------------------------------------------------
# PDF DOCUMENT
# --------------------------------------------------

doc = SimpleDocTemplate(
    OUTPUT_FILE,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=55,
    bottomMargin=45
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontSize=23,
    leading=30,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading1"],
    fontSize=16,
    leading=21,
    textColor=colors.HexColor("#17365D"),
    spaceBefore=12,
    spaceAfter=12
))

styles.add(ParagraphStyle(
    name="SubHeading",
    parent=styles["Heading2"],
    fontSize=12,
    leading=16,
    textColor=colors.HexColor("#2874A6"),
    spaceBefore=8,
    spaceAfter=6
))

styles.add(ParagraphStyle(
    name="BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=9.5,
    leading=15,
    alignment=TA_JUSTIFY,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="CenterText",
    parent=styles["BodyText"],
    alignment=TA_CENTER,
    fontSize=11,
    leading=17
))

story = []

# --------------------------------------------------
# HEADER AND FOOTER
# --------------------------------------------------

def add_page_number(canvas, document):
    canvas.saveState()

    page_width, page_height = A4

    if document.page > 1:
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)

        canvas.drawString(
            45,
            page_height - 30,
            "Market Basket Analysis - Machine Learning"
        )

        canvas.drawRightString(
            page_width - 45,
            25,
            f"Page {document.page}"
        )

        canvas.setStrokeColor(colors.lightgrey)
        canvas.line(45, 38, page_width - 45, 38)

    canvas.restoreState()


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def add_heading(text):
    story.append(Paragraph(text, styles["SectionHeading"]))
    story.append(HRFlowable(
        width="100%",
        thickness=0.7,
        color=colors.HexColor("#2874A6")
    ))
    story.append(Spacer(1, 10))


def add_paragraph(text):
    story.append(Paragraph(text, styles["BodyTextCustom"]))


def add_subheading(text):
    story.append(Paragraph(text, styles["SubHeading"]))


def add_table(data, widths):
    table = Table(data, colWidths=widths, repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#17365D")),

        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),

        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),

        ("FONTSIZE", (0, 0), (-1, -1), 8.5),

        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),

        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),

        ("LEFTPADDING", (0, 0), (-1, -1), 7),

        ("RIGHTPADDING", (0, 0), (-1, -1), 7),

        ("TOPPADDING", (0, 0), (-1, -1), 8),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EAF2F8")])
    ]))

    story.append(table)
    story.append(Spacer(1, 15))


def add_graph(filename, caption):
    path = os.path.join(GRAPH_DIR, filename)

    if os.path.exists(path):
        story.append(Spacer(1, 8))

        img = Image(path, width=6.0 * inch, height=3.4 * inch)
        img.hAlign = "CENTER"

        story.append(img)

        story.append(Paragraph(
            caption,
            styles["CenterText"]
        ))

        story.append(Spacer(1, 15))


# --------------------------------------------------
# COVER PAGE
# --------------------------------------------------

story.append(Spacer(1, 65))

story.append(Paragraph(
    "PROJECT REPORT",
    styles["CoverTitle"]
))

story.append(Spacer(1, 30))

story.append(Paragraph(
    PROJECT_TITLE,
    styles["CoverTitle"]
))

story.append(Spacer(1, 35))

story.append(Paragraph(
    "<b>Domain: Machine Learning</b>",
    styles["CenterText"]
))

story.append(Spacer(1, 45))

story.append(Paragraph(
    "<b>Submitted By</b>",
    styles["CenterText"]
))

story.append(Spacer(1, 8))

story.append(Paragraph(
    "Manshi Verma",
    styles["CenterText"]
))

story.append(Paragraph(
    "B.Tech - Computer Science and Engineering",
    styles["CenterText"]
))

story.append(Spacer(1, 35))

story.append(Paragraph(
    "<b>Major Project</b>",
    styles["CenterText"]
))

story.append(PageBreak())

# --------------------------------------------------
# ABSTRACT
# --------------------------------------------------

add_heading("ABSTRACT")

add_paragraph(
    "Market Basket Analysis is a Machine Learning-based technique "
    "used to discover relationships and purchasing patterns among "
    "products in transactional data. This project develops an "
    "intelligent product recommendation system using the Online "
    "Retail II dataset."
)

add_paragraph(
    "The project applies data preprocessing, frequent itemset mining, "
    "association rule generation, and product recommendation techniques. "
    "Apriori and FP-Growth algorithms are implemented to identify "
    "frequently purchased product combinations."
)

add_paragraph(
    "The discovered relationships are used to generate product "
    "recommendations and business insights. A Flask-based web dashboard "
    "allows users to select a product and view relevant recommendations."
)

# --------------------------------------------------
# INTRODUCTION
# --------------------------------------------------

add_heading("1. INTRODUCTION")

add_paragraph(
    "In modern retail businesses, understanding customer purchasing "
    "behaviour is important for improving sales and customer satisfaction. "
    "Customers often purchase multiple products together, and identifying "
    "these combinations can help businesses make better decisions."
)

add_paragraph(
    "Market Basket Analysis uses association rule mining to discover "
    "relationships between products purchased in the same transaction. "
    "These relationships can be used for cross-selling, product bundling, "
    "and recommendation systems."
)

# --------------------------------------------------
# OBJECTIVES
# --------------------------------------------------

add_heading("2. PROJECT OBJECTIVES")

objectives = [
    "To analyze real-world retail transaction data.",
    "To clean and preprocess transactional records.",
    "To create a binary shopping basket.",
    "To implement Apriori and FP-Growth algorithms.",
    "To generate association rules using support, confidence, and lift.",
    "To develop an intelligent product recommendation engine.",
    "To visualize product relationships through network graphs.",
    "To develop a Flask-based interactive dashboard.",
    "To generate useful business insights from discovered patterns."
]

for item in objectives:
    add_paragraph("• " + item)

# --------------------------------------------------
# DATASET
# --------------------------------------------------

add_heading("3. DATASET DESCRIPTION")

add_paragraph(
    "The project uses the Online Retail II dataset, which contains "
    "transactional records of a UK-based online retail business. "
    "The dataset includes two sheets covering the periods "
    "2009-2010 and 2010-2011."
)

dataset = [
    ["Attribute", "Description"],
    ["Invoice", "Unique invoice number"],
    ["StockCode", "Product identification code"],
    ["Description", "Product name"],
    ["Quantity", "Number of units purchased"],
    ["InvoiceDate", "Date and time of transaction"],
    ["Price", "Unit price of product"],
    ["Customer ID", "Customer identification number"],
    ["Country", "Customer's country"]
]

add_table(dataset, [130, 350])

add_paragraph(
    "<b>Original Records:</b> 1,067,371<br/>"
    "<b>Cleaned Records:</b> 1,007,913<br/>"
    "<b>Transactions:</b> 40,079<br/>"
    "<b>Products:</b> 4,917<br/>"
    "<b>Unique Customers:</b> 5,878<br/>"
    "<b>Countries:</b> 43"
)

# --------------------------------------------------
# TECHNOLOGIES
# --------------------------------------------------

add_heading("4. TECHNOLOGIES USED")

technology_data = [
    ["Technology", "Purpose"],
    ["Python", "Main programming language"],
    ["Pandas", "Data manipulation and preprocessing"],
    ["NumPy", "Numerical operations"],
    ["MLxtend", "Frequent itemset mining and association rules"],
    ["Scikit-learn", "Machine Learning ecosystem"],
    ["Matplotlib", "Data visualization"],
    ["Seaborn", "Statistical visualization"],
    ["NetworkX", "Product relationship network"],
    ["Flask", "Web application development"],
    ["HTML and CSS", "Dashboard interface"]
]

add_table(technology_data, [145, 335])

# --------------------------------------------------
# METHODOLOGY
# --------------------------------------------------

add_heading("5. PROJECT METHODOLOGY")

steps = [
    ("Data Collection",
     "The Online Retail II dataset is used as the primary data source."),

    ("Data Preprocessing",
     "Missing product descriptions, duplicate records, cancelled "
     "invoices, and invalid quantity or price values are handled."),

    ("Transaction Analysis",
     "The cleaned dataset is analyzed to identify transactions, "
     "products, customers, and countries."),

    ("Basket Creation",
     "Transactions are converted into a binary shopping basket "
     "where 1 represents product presence and 0 represents absence."),

    ("Frequent Itemset Mining",
     "Apriori and FP-Growth algorithms are applied to discover "
     "frequently purchased product combinations."),

    ("Association Rule Mining",
     "Rules are generated and evaluated using support, confidence, "
     "and lift."),

    ("Recommendation Generation",
     "The recommendation engine suggests related products based "
     "on discovered association rules."),

    ("Visualization and Dashboard",
     "Graphs and an interactive Flask dashboard present the "
     "results in an understandable format.")
]

for title, description in steps:
    add_subheading(title)
    add_paragraph(description)

# --------------------------------------------------
# ALGORITHMS
# --------------------------------------------------

add_heading("6. ALGORITHMS USED")

add_subheading("6.1 Apriori Algorithm")

add_paragraph(
    "Apriori is a frequent itemset mining algorithm that identifies "
    "frequently occurring item combinations. It uses the principle "
    "that every subset of a frequent itemset must also be frequent."
)

add_subheading("6.2 FP-Growth Algorithm")

add_paragraph(
    "FP-Growth is an efficient frequent pattern mining algorithm. "
    "It uses an FP-Tree structure to discover frequent itemsets "
    "without generating candidate itemsets in the same manner as Apriori."
)

add_subheading("6.3 Association Rule Mining")

add_paragraph(
    "Association rules identify relationships between products. "
    "The following measures are used:"
)

add_paragraph(
    "<b>Support:</b> Frequency with which an itemset occurs "
    "in all transactions."
)

add_paragraph(
    "<b>Confidence:</b> Probability that a transaction containing "
    "the antecedent also contains the consequent."
)

add_paragraph(
    "<b>Lift:</b> Measures the strength of an association compared "
    "with the expected occurrence of the consequent."
)

# --------------------------------------------------
# RESULTS
# --------------------------------------------------

add_heading("7. EXPERIMENTAL RESULTS")

results = [
    ["Metric", "Result"],
    ["Original Records", "1,067,371"],
    ["Cleaned Records", "1,007,913"],
    ["UK Transactions", "36,535"],
    ["Products in Basket", "5,327"],
    ["Filtered Products for Mining", "1,739"],
    ["Apriori Frequent Itemsets", "6,077"],
    ["FP-Growth Frequent Itemsets", "6,077"],
    ["Association Rules", "4,737"],
    ["Original Product Network", "568 products, 1,234 connections"],
    ["Filtered Product Network", "14 products, 30 connections"]
]

add_table(results, [235, 245])

add_paragraph(
    "Apriori and FP-Growth generated 6,077 frequent itemsets each "
    "using the same mining configuration. Association rule mining "
    "generated 4,737 rules after applying the selected thresholds."
)

# --------------------------------------------------
# VISUALIZATIONS
# --------------------------------------------------

add_heading("8. DATA VISUALIZATION")

add_subheading("8.1 Top Selling Products")

add_graph(
    "top_products.png",
    "Figure 1: Top Selling Products"
)

add_subheading("8.2 Frequent Itemsets")

add_graph(
    "frequent_itemsets.png",
    "Figure 2: Frequent Itemsets"
)

add_subheading("8.3 Association Rules")

add_graph(
    "association_rules.png",
    "Figure 3: Association Rule Analysis"
)

add_subheading("8.4 Product Relationship Network")

add_graph(
    "product_network_readable.png",
    "Figure 4: Product Relationship Network"
)

# --------------------------------------------------
# BUSINESS INSIGHTS
# --------------------------------------------------

add_heading("9. BUSINESS INSIGHTS AND APPLICATIONS")

add_paragraph(
    "The discovered association rules provide useful information "
    "about products that are frequently purchased together. "
    "Retail businesses can use these patterns to improve product "
    "placement and recommendation strategies."
)

insights = [
    "Product Bundling: Frequently associated products can be offered together.",
    "Cross-Selling: Related products can be recommended to customers.",
    "Store Layout: Related products can be placed near each other.",
    "Inventory Planning: Product relationships can support stock planning.",
    "Promotional Strategies: Product combinations can be used for offers.",
    "Online Recommendations: The recommendation engine can suggest "
    "related products during shopping."
]

for item in insights:
    add_paragraph("• " + item)

add_paragraph(
    "Association rules indicate relationships in historical transactions. "
    "They do not establish that one product purchase causes another. "
    "Business decisions should also consider support, sales volume, "
    "profit margins, and customer demand."
)

# --------------------------------------------------
# WEB DASHBOARD
# --------------------------------------------------

add_heading("10. WEB APPLICATION")

add_paragraph(
    "A Flask-based web dashboard is developed to provide an "
    "interactive interface for the recommendation system. "
    "Users can enter a product name and view associated product "
    "recommendations along with confidence and lift values."
)

add_paragraph(
    "The dashboard also displays project statistics, visualizations, "
    "and a facility to access the generated PDF report."
)

# --------------------------------------------------
# LIMITATIONS
# --------------------------------------------------

add_heading("11. LIMITATIONS")

limitations = [
    "The quality of recommendations depends on historical transaction data.",
    "Rare products may not generate sufficient association rules.",
    "The selected support and confidence thresholds influence the results.",
    "The current recommendation system is based on association rules "
    "rather than individual customer preferences.",
    "Historical purchasing patterns may not always represent future demand."
]

for item in limitations:
    add_paragraph("• " + item)

# --------------------------------------------------
# FUTURE SCOPE
# --------------------------------------------------

add_heading("12. FUTURE SCOPE")

future_scope = [
    "Integration with real-time retail transaction systems.",
    "Development of personalized customer recommendations.",
    "Use of additional Machine Learning techniques.",
    "Optimization of recommendation performance.",
    "Deployment of the application on a cloud platform.",
    "Integration with e-commerce platforms."
]

for item in future_scope:
    add_paragraph("• " + item)

# --------------------------------------------------
# CONCLUSION
# --------------------------------------------------

add_heading("13. CONCLUSION")

add_paragraph(
    "The Market Basket Analysis and Intelligent Product Recommendation "
    "System successfully identifies purchasing patterns from retail "
    "transaction data using frequent itemset mining and association "
    "rule techniques."
)

add_paragraph(
    "The implementation of Apriori and FP-Growth, along with product "
    "recommendations and network visualization, demonstrates how "
    "Machine Learning techniques can support retail decision-making."
)

add_paragraph(
    "The Flask dashboard provides an interactive way to explore "
    "product recommendations. Overall, the project demonstrates "
    "the practical application of Machine Learning in retail "
    "product recommendation systems."
)

# --------------------------------------------------
# REFERENCES
# --------------------------------------------------

add_heading("14. REFERENCES")

references = [
    "Online Retail II Dataset - UCI Machine Learning Repository.",
    "Python Documentation - https://docs.python.org/3/",
    "Pandas Documentation - https://pandas.pydata.org/docs/",
    "MLxtend Documentation - https://rasbt.github.io/mlxtend/",
    "Flask Documentation - https://flask.palletsprojects.com/",
    "NetworkX Documentation - https://networkx.org/documentation/"
]

for ref in references:
    add_paragraph("• " + ref)

# --------------------------------------------------
# GENERATE PDF
# --------------------------------------------------

doc.build(
    story,
    onFirstPage=add_page_number,
    onLaterPages=add_page_number
)

print("\nProfessional PDF Report Generated Successfully!")
print("File:", OUTPUT_FILE)
print("Domain:", DOMAIN)
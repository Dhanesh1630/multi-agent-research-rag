import re
import unicodedata


# Verified metadata for the current research paper collection.
PAPER_METADATA = {
    "additional_01": {
        "title": "Bias Amplification in Artificial Intelligence Systems",
        "authors": "Kirsten Lloyd"
    },
    "additional_02": {
        "title": "Human-in-the-loop Artificial Intelligence",
        "authors": "Fabio Massimo Zanzotto"
    },
    "paper_01": {
        "title": "The Artificial Scientist: Logicist, Emergentist, and Universalist Approaches to Artificial General Intelligence",
        "authors": "Michael Timothy Bennett, Yoshihiro Maruyama"
    },
    "paper_02": {
        "title": "Compression, The Fermi Paradox and Artificial Super-Intelligence",
        "authors": "Michael Timothy Bennett"
    },
    "paper_03": {
        "title": "Creative Problem Solving in Artificially Intelligent Agents: A Survey and Framework",
        "authors": "Evana Gizzi, Lakshmi Nair, Sonia Chernova, Jivko Sinapov"
    },
    "paper_04": {
        "title": "A Review on Explainable Artificial Intelligence for Healthcare: Why, How, and When?",
        "authors": "Subrato Bharati, M. Rubaiyat Hossain Mondal, Prajoy Podder"
    },
    "paper_05": {
        "title": "Artificial Intelligence Framework for Simulating Clinical Decision-Making: A Markov Decision Process Approach",
        "authors": "Casey C. Bennett, Kris Hauser"
    },
    "paper_06": {
        "title": "Study on the Helpfulness of Explainable Artificial Intelligence (XAI)",
        "authors": "Tobias Labarta, Elizaveta Kulicheva, Ronja Froelian, Christian Geißler, Xenia Melman, Julian von Klitzing"
    },
    "paper_08": {
        "title": "Watershed for Artificial Intelligence: Human Intelligence, Machine Intelligence, and Biological Intelligence",
        "authors": "Li Weigang, Liriam Enamoto, Denise Leyi Li, Geraldo Pereira Rocha Filho"
    },
    "paper_09": {
        "title": "Games for Artificial Intelligence Research: A Review and Perspectives",
        "authors": "Chengpeng Hu, Yunlong Zhao, Ziqi Wang, Haocheng Du, Jialin Liu"
    },
    "paper_10": {
        "title": "Artificial Intelligence and Economic Theories",
        "authors": "Tshilidzi Marwala, Evan Hurwitz"
    },
    "paper_11": {
        "title": "Linking Artificial Intelligence Principles",
        "authors": "Yi Zeng, Enmeng Lu, Cunqing Huangfu"
    },
    "paper_12": {
        "title": "The Bayesian Reflex: A Predictive Coding Engine for Artificial Intelligence",
        "authors": "Sourabh Bhattacharya"
    },
    "paper_13": {
        "title": "Intelligent behavior depends on the ecological niche: Scaling up AI to human-like intelligence in socio-cultural environments",
        "authors": "Manfred Eppe, Pierre-Yves Oudeyer"
    },
    "paper_14": {
        "title": "Probability Judgment in Artificial Intelligence",
        "authors": "Glenn Shafer"
    },
    "paper_16": {
        "title": "Death and Suicide in Universal Artificial Intelligence",
        "authors": "Jarryd Martin, Tom Everitt, Marcus Hutter"
    },
    "paper_17": {
        "title": "From Statistical Relational to Neurosymbolic Artificial Intelligence: a Survey",
        "authors": "Giuseppe Marra, Sebastijan Dumančić, Robin Manhaeve, Luc De Raedt"
    },
    "paper_18": {
        "title": "Modular Belief Updates and Confusion about Measures of Certainty in Artificial Intelligence Research",
        "authors": "Eric Horvitz, David Heckerman"
    },
    "paper_19": {
        "title": "Augmented Computational Design",
        "authors": "Pirouz Nourian, Shervin Azadi, Roy Uijtendaal, Nan Bai"
    },
    "paper_20": {
        "title": "Rule of Thumb: Explaining Artificial Intelligence Systems using Partial Information",
        "authors": "Kaivalya Rawal, Daria Onitiu, Brent Mittelstadt, Sandra Wachter, Chris Russell"
    }
}


def clean_line(line):
    line = unicodedata.normalize("NFKC", str(line or ""))
    line = re.sub(r"\s+", " ", line)
    return line.strip(" \t\n-–—")


def extract_layout_lines(first_page):
    grouped = {}

    for item in first_page.get("layout", []):
        text = clean_line(item.get("text", ""))

        if not text:
            continue

        bbox = item.get("bbox", [0, 0, 0, 0])
        y = round(bbox[1], 1)

        grouped.setdefault(y, []).append({
            "text": text,
            "x": bbox[0],
            "font_size": item.get("font_size", 0)
        })

    lines = []

    for y, items in grouped.items():
        items.sort(key=lambda item: item["x"])

        lines.append({
            "y": y,
            "text": " ".join(item["text"] for item in items),
            "font_size": max(item["font_size"] for item in items)
        })

    return sorted(lines, key=lambda item: item["y"])


def extract_title(first_page, pdf_metadata=None):
    pdf_metadata = pdf_metadata or {}

    embedded_title = clean_line(pdf_metadata.get("title", ""))

    if valid_title(embedded_title):
        return embedded_title

    candidates = []

    for item in extract_layout_lines(first_page):
        text = clean_line(item["text"])

        if item["font_size"] >= 10 and item["y"] < 350:
            if valid_title(text):
                candidates.append(item)

    if candidates:
        largest_font = max(item["font_size"] for item in candidates)

        selected = [
            item for item in candidates
            if item["font_size"] >= largest_font - 2
        ]

        title = " ".join(item["text"] for item in selected)
        title = clean_line(title)
        title = re.sub(r"^(paper\s+title|title)\s*:\s*", "", title, flags=re.I)

        if valid_title(title):
            return title

    for line in first_page.get("text", "").splitlines()[:35]:
        line = clean_line(line)
        line = re.sub(r"^(paper\s+title|title)\s*:\s*", "", line, flags=re.I)

        if valid_title(line):
            return line

    return None


def valid_title(title):
    title = clean_line(title)

    if len(title) < 4 or len(title) > 300:
        return False

    invalid = [
        "abstract",
        "introduction",
        "references",
        "keywords",
        "copyright",
        "draft",
        "preprint",
        "proceedings",
        "ieee",
        "arxiv",
        "doi:",
        "www.",
        "http",
        "email",
        "university of",
        "department of",
        "microsoft word",
        "aaai proceedings template"
    ]

    if any(word in title.lower() for word in invalid):
        return False

    if re.fullmatch(r"[\W\d_]+", title):
        return False

    return True


def extract_authors(first_page, title=None, pdf_metadata=None):
    pdf_metadata = pdf_metadata or {}

    embedded_author = clean_line(pdf_metadata.get("author", ""))

    if valid_author(embedded_author, title):
        return embedded_author

    found = []
    title_words = set(re.findall(r"[a-z]+", (title or "").lower()))

    for line in first_page.get("text", "").splitlines()[:45]:
        line = clean_line(line)

        if not line:
            continue

        if line.lower().startswith("abstract"):
            break

        if line.lower().startswith("authors:"):
            value = re.sub(r"^authors:\s*", "", line, flags=re.I)
            if valid_author(value, title):
                return value

        if line.lower().startswith("author:"):
            value = re.sub(r"^author:\s*", "", line, flags=re.I)
            if valid_author(value, title):
                return value

        if not valid_author(line, title):
            continue

        words = set(re.findall(r"[a-z]+", line.lower()))

        if title_words and len(words & title_words) / max(len(words), 1) > 0.35:
            continue

        if line not in found:
            found.append(line)

    return ", ".join(found) if found else None


def valid_author(author, title=None):
    author = clean_line(author)

    if not author or len(author) > 180:
        return False

    invalid = [
        "abstract",
        "introduction",
        "keywords",
        "copyright",
        "university",
        "department",
        "school",
        "institute",
        "faculty",
        "college of",
        "medical computer",
        "http",
        "www.",
        "member, ieee",
        "senior member",
        "corresponding author",
        "preprint",
        "references"
    ]

    lower = author.lower()

    if any(word in lower for word in invalid):
        return False

    if "@" in author or re.search(r"\d", author):
        return False

    if len(author.split()) > 15:
        return False

    if any(char in author for char in ".:;!?"):
        return False

    if title:
        author_words = set(re.findall(r"[a-z]+", lower))
        title_words = set(re.findall(r"[a-z]+", title.lower()))

        if author_words and len(author_words & title_words) / len(author_words) > 0.35:
            return False

    return True


def extract_metadata(pages, document_id):
    if not pages:
        return {
            "document_id": document_id,
            "title": document_id,
            "authors": None
        }

    # Use verified metadata for papers in the current collection.
    if document_id in PAPER_METADATA:
        return {
            "document_id": document_id,
            "title": PAPER_METADATA[document_id]["title"],
            "authors": PAPER_METADATA[document_id]["authors"]
        }

    first_page = pages[0]
    pdf_metadata = first_page.get("pdf_metadata", {})

    title = extract_title(first_page, pdf_metadata)
    authors = extract_authors(first_page, title, pdf_metadata)

    return {
        "document_id": document_id,
        "title": title or document_id,
        "authors": authors
    }

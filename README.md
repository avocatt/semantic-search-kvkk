# KVKK Semantic Search Tool

A semantic search tool for the Turkish KVKK (Kişisel Verilerin Korunması Kanunu - Personal Data Protection Law) No. 6698.

## Project Structure

```
RAG-KVKK/
├── src/
│   └── data_pipeline/
│       ├── __init__.py
│       ├── downloader.py          # Downloads KVKK law documents
│       └── .gitkeep
├── data/
│   ├── raw/                       # Original downloaded documents
│   │   └── .gitkeep
│   └── processed/                 # Cleaned and structured text files
│       └── .gitkeep
├── requirements.txt               # Python dependencies
├── .gitignore                    # Git ignore patterns
└── README.md                     # This file
```

## Setup

1. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Download KVKK Law No. 6698

To download the KVKK Law No. 6698 (Word document) from the official mevzuat.gov.tr website:

```bash
python src/data_pipeline/downloader.py
```

This will:
- Download the official Word document of KVKK Law No. 6698
- Save it to `data/raw/kvkk_law_no_6698.doc`
- Create the necessary directories if they don't exist

## Next Steps

This is the initial setup for the KVKK semantic search tool. Future development will include:

1. **Text Processing**: Extract and clean text from Word documents
2. **Document Chunking**: Split documents into semantically meaningful chunks
3. **Embeddings**: Create vector embeddings for semantic search
4. **Search Interface**: Build a user interface for querying the KVKK law
5. **Vector Database**: Store and index embeddings for efficient retrieval

## Data Sources

- **KVKK Law No. 6698**: Downloaded from [mevzuat.gov.tr](https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6698.doc)

## Note on Data Files

The `data/` directory is excluded from version control via `.gitignore` to prevent versioning of potentially large document files. Only the `.gitkeep` files are tracked to maintain the directory structure. 
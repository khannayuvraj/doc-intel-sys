from pipelines.doc_pipeline import DocumentPipeline

def main():
    print("Starting Document Intelligence System...")
    pipeline = DocumentPipeline()
    pipeline.run("data/samples/sample_doc.png")

if __name__ == "__main__":
    main()

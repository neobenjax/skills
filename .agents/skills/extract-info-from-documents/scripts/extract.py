import sys
import os
import datetime
import traceback

def interactive_connect_llm():
    print("=" * 60)
    print("  MarkItDown LLM Image Captioning Setup (/connect-llm)")
    print("=" * 60)
    print("\nEnabling LLM image captioning allows MarkItDown to generate detailed AI descriptions for images inside documents.\n")
    print("Supported Models / Providers:")
    print("  1. OpenAI (gpt-4o / gpt-4o-mini)")
    print("  2. Azure OpenAI")
    print("\nHow to obtain your API key:")
    print("  - OpenAI: Log in to https://platform.openai.com/api-keys and generate a secret key.")
    print("  - Azure OpenAI: Access your Azure Portal OpenAI resource endpoint and key.\n")
    print("Environment Setup:")
    print("  Windows CMD:        set OPENAI_API_KEY=your_api_key_here")
    print("  Windows PowerShell: $env:OPENAI_API_KEY=\"your_api_key_here\"")
    print("  Linux/macOS:        export OPENAI_API_KEY=\"your_api_key_here\"")
    print("=" * 60)

def extract_document_info(file_path, output_dir="extracted-documents-catalog"):
    try:
        from markitdown import MarkItDown
    except ImportError:
        print("Error: 'markitdown' library is not installed.")
        print("Please install it using: pip install markitdown (or pip install \"markitdown[all]\")")
        sys.exit(1)

    if not os.path.exists(file_path):
        print(f"Error: Specified input file '{file_path}' does not exist.")
        sys.exit(1)

    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    filename = os.path.basename(file_path)
    title, ext = os.path.splitext(filename)
    output_md_path = os.path.join(output_dir, f"{title}.md")
    timestamp = datetime.datetime.now().isoformat()

    # Check for optional LLM integration (OpenAI API key)
    llm_enabled = False
    llm_client = None
    openai_key = os.environ.get("OPENAI_API_KEY")

    if openai_key:
        try:
            from openai import OpenAI
            llm_client = OpenAI(api_key=openai_key)
            llm_enabled = True
            print("LLM client detected and initialized (OpenAI).")
        except Exception as e:
            print(f"Warning: OPENAI_API_KEY found, but failed to initialize OpenAI client: {e}")

    try:
        if llm_enabled and llm_client:
            md = MarkItDown(llm_client=llm_client, llm_model="gpt-4o")
        else:
            md = MarkItDown()

        print(f"Converting document '{filename}' using MarkItDown...")
        result = md.convert(file_path)
        markdown_text = result.text_content if hasattr(result, 'text_content') else str(result)

    except Exception as e:
        print(f"Error converting document '{file_path}': {e}")
        traceback.print_exc()
        sys.exit(1)

    # Construct OKF YAML Frontmatter metadata + content
    try:
        with open(output_md_path, 'w', encoding='utf-8') as f:
            f.write("---\n")
            f.write(f"title: \"{title}\"\n")
            f.write(f"timestamp: \"{timestamp}\"\n")
            f.write(f"source_file: \"{filename}\"\n")
            f.write(f"file_extension: \"{ext}\"\n")
            f.write(f"llm_captioning_enabled: {str(llm_enabled).lower()}\n")
            f.write("---\n\n")
            f.write(markdown_text)

        print(f"Extraction complete! Results saved to: {output_md_path}")
    except Exception as e:
        print(f"Error writing Markdown output file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--connect-llm":
        interactive_connect_llm()
        sys.exit(0)

    if len(sys.argv) < 2:
        print("Usage: python extract.py <input_document_path> [output_dir]")
        print("   or: python extract.py --connect-llm")
        sys.exit(1)

    input_path = sys.argv[1]
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "extracted-documents-catalog"
    extract_document_info(input_path, out_dir)

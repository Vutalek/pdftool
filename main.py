from src.cli import CLIApplication

app = CLIApplication()

# python main.py --op merge --files f1.pdf f2.pdf -o out.pdf
if __name__ == "__main__":
    app.run()
from src.dummy import DummyApplication

app = DummyApplication()

# python main.py --op merge --files f1.pdf f2.pdf -o out.pdf
if __name__ == "__main__":
    app.run()
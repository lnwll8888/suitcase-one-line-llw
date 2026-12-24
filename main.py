import os

LINE = "You packed three chargers, wore the same hoodie for four days, and somehow I'm the one who came home heavier."

def main():
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()

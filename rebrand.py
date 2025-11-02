import os
import re

# --- Settings ---
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))  # Current script directory

# colors (inspired by tech/neon look)
OLD_COLORS = [
    "#00ffaa", "#00ffcc", "#1abc9c", "#16a085",
    "#00bcd4", "#009688"
]
NEW_PRIMARY = "#00ffff"   # neon cyan
NEW_SECONDARY = "#0a0a0a" # dark background

# --- Process all text-based files ---
text_extensions = (".html", ".css", ".js", ".json", ".txt", ".md")

processed_files = 0
for root, _, files in os.walk(CURRENT_DIR):
    for file in files:
        if file.endswith(text_extensions):
            path = os.path.join(root, file)
            try:
                print(f"Processing: {os.path.relpath(path, CURRENT_DIR)}")
                
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()

                # Replace brand names
                content = re.sub(r"\bXYLO\b", "ZENO", content)
                content = re.sub(r"\bXylo\b", "ZENO", content)
                content = re.sub(r"\bxylo\b", "zeno", content)

                # Replace color codes
                for old in OLD_COLORS:
                    content = content.replace(old, NEW_PRIMARY)

                # Add dark background hint (for CSS body or html)
                content = re.sub(
                    r"body\s*{",
                    f"body {{ background-color: {NEW_SECONDARY}; color: #e0faff;",
                    content
                )

                with open(path, "w", encoding="utf-8") as f:
                    f.write(content)
                processed_files += 1
                
            except Exception as e:
                print(f"Error processing {file}: {str(e)}")

print(f"✅ Rebranding complete! Successfully processed {processed_files} files.")
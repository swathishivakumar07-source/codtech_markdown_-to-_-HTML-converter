def simple_markdown_to_html(text):
    lines = text.split('\n')
    html_lines = []
    
    for line in lines:
        if line.startswith('# '):
            html_lines.append(f"<h1>{line[2:]}</h1>")
        elif line.startswith('## '):
            html_lines.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith('**') and line.endswith('**'):
            html_lines.append(f"<b>{line[2:-2]}</b>")
        elif line.startswith('*') and line.endswith('*'):
            html_lines.append(f"<i>{line[1:-1]}</i>")
        else:
            html_lines.append(f"<p>{line}</p>")
    
    return '\n'.join(html_lines)

print("=== MARKDOWN TO HTML CONVERTER ===")
print("Type Markdown. 'END' nu type panni mudinga:\n")

md_lines = []
while True:
    line = input()
    if line == "END":
        break
    md_lines.append(line)

md_text = "\n".join(md_lines)
html_output = simple_markdown_to_html(md_text)

with open("output.html", "w") as f:
    f.write(f"<html><body>\n{html_output}\n</body></html>")

print("\n✅ SUCCESS! 'output.html' create aagiduchu")
print("📄 HTML Output:")
print(html_output)
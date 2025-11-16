import pyfiglet
import re
from typing import Optional

def generate_ascii_art(text: str, font: str = "big") -> list[str]:
    ascii_art = pyfiglet.figlet_format(text, font=font)
    return ascii_art.split('\n')

def escape_backslashes(line: str) -> str:
    return line.replace('\\', '\\\\')

def generate_java_method(
    text: str,
    hex_color: str,
    class_name: str = "McStreamLink",
    plugin_display_name: str = None,
    font: str = "big"
) -> str:
    
    if not plugin_display_name:
        plugin_display_name = f"mc-{text}"
    
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    
    ascii_lines = generate_ascii_art(text, font)
    
    java_code = []
    java_code.append("public void printStartup() {")
    java_code.append(f'    String main = "\\u001B[38;2;{r};{g};{b}m";')
    java_code.append('    String reset = "\\u001B[0m";')
    java_code.append(f'    String software = {class_name}.getInstance().getServer().getName();')
    java_code.append(f'    String version = {class_name}.getInstance().getServer().getVersion();')
    java_code.append('')
    java_code.append('    info("");')
    
    for line in ascii_lines:
        if line.strip():  # Csak nem üres sorokat
            escaped_line = escape_backslashes(line)
            java_code.append(f'    info("{{}}{escaped_line}{{}}", main, reset);')
    
    java_code.append('    info("");')
    
    java_code.append('    info("{}  The plugin successfully started.{}", main, reset);')
    java_code.append(f'    info("{{}}  {plugin_display_name} {{}} {{}}{{}}", main, software, version, reset);')
    java_code.append('    info("{}  Discord @ dc.mongenscave.com{}", main, reset);')
    java_code.append('    info("");')
    
    java_code.append('}')
    
    return '\n'.join(java_code)

def main():
    print("=" * 60)
    print("printStartup Method Generator")
    print("=" * 60)
    print()
    
    text = input("ASCII Art szöveg (pl. StreamLink): ").strip()
    if not text:
        print("✗ Szöveg megadása kötelező!")
        return
    
    hex_color = input("Hex színkód (pl. BD3E4B): ").strip()
    if not hex_color:
        hex_color = "BD3E4B"
    
    class_name = input(f"Osztály neve (pl. Mc{text}): ").strip()
    if not class_name:
        class_name = f"Mc{text}"
    
    plugin_display_name = input(f"Plugin név (pl. mc-{text}): ").strip()
    if not plugin_display_name:
        plugin_display_name = f"mc-{text}"
    
    font = input("Font típus (alapértelmezett: big): ").strip()

    if not font:
        font = "big"
    
    java_method = generate_java_method(text, hex_color, class_name, plugin_display_name, font)
    
    output_file = f"{text.lower()}_startup.txt"
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(java_method)
    
    print("\nElőnézet:")
    print("-" * 60)
    print(java_method)
    print("-" * 60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("Megszakítva")
    except Exception as e:
        print(f"Hiba: {e}")

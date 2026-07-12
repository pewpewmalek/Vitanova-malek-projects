import re

def number_references(text: str, refs: list[str]) -> str:
    markers = re.findall(r"\[REF:([^\]]+)\]", text)
    ref_map = {}
    counter = 1
    for m in markers:
        if m not in ref_map:
            ref_map[m] = counter
            counter += 1
            
    def replace_func(match):
        key = match.group(1)
        return f"[{ref_map[key]}]"
        
    numbered_text = re.sub(r"\[REF:([^\]]+)\]", replace_func, text)
    appended_refs = []
    for key, num in sorted(ref_map.items(), key=lambda x: x[1]):
        matching_ref = next((r for r in refs if key in r), key)
        appended_refs.append(f"{num}. {matching_ref}")
        
    return f"{numbered_text}\n\nReference list:\n" + "\n".join(appended_refs)

if __name__ == "__main__":
    sample_text = "As seen in [REF:Smith2024] and [REF:Adams2025]."
    sample_refs = ["Smith2024: Smith et al.", "Adams2025: Adams et al."]
    print(number_references(sample_text, sample_refs))

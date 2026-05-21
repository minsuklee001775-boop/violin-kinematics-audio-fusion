import os
import re
import shutil
import unicodedata
from moviepy.editor import VideoFileClip

# Configuration
RAW_DIR = './data/raw_videos'
OUT_DIR = './data/standardized_videos'

def normalize_name(raw_name: str) -> str:
    """Normalize unicode characters for LaTeX compatibility."""
    normalized = unicodedata.normalize('NFKD', raw_name).encode('ASCII', 'ignore').decode('utf-8')
    return "".join([p.capitalize() for p in normalized.split('_') if p])

def parse_metadata(filename: str):
    """Extract competition metadata from raw filename using regex."""
    name_part = filename.replace('.mp4', '')
    match = re.search(r'_(\d{2})(Mont|Q|MH)_', name_part)
    
    if not match:
        return None
        
    year = "20" + match.group(1)
    comp_map = {'Mont': 'Montreal', 'Q': 'QueenElisabeth', 'MH': 'MichaelHill'}
    comp = comp_map.get(match.group(2))
    
    parsed_name = normalize_name(name_part[:match.start()])
    after_comp = name_part[match.end():]
    
    outcome = '1' if 'Win' in after_comp else '0'
    
    if 'Bach' in after_comp: rep = 'Bach'
    elif 'Ysaye' in after_comp: rep = 'Ysaye'
    elif 'Paga' in after_comp: rep = 'Paganini'
    else: return None
    
    new_filename = f"{comp}_{year}_{outcome}_{parsed_name}_{rep}.mp4"
    return new_filename, comp, year, rep, parsed_name

def standardize_videos():
    os.makedirs(OUT_DIR, exist_ok=True)
    valid_files = [f for f in os.listdir(RAW_DIR) if f.endswith(".mp4")]
    
    for raw_file in valid_files:
        parsed = parse_metadata(raw_file)
        if not parsed:
            continue
            
        new_filename, comp, year, rep, parsed_name = parsed
        raw_path = os.path.join(RAW_DIR, raw_file)
        out_path = os.path.join(OUT_DIR, new_filename)
        
        # Section 3.1: Temporal slicing for specific cohorts
        try:
            if parsed_name == "AniaFilochowska" and rep == "Bach" and year == "2015":
                with VideoFileClip(raw_path) as video:
                    video.subclip(1, min(11, video.duration)).write_videofile(
                        out_path, codec="libx264", audio_codec="aac", logger=None)
            
            elif comp == "MichaelHill":
                with VideoFileClip(raw_path) as video:
                    video.subclip(0, min(10, video.duration)).write_videofile(
                        out_path, codec="libx264", audio_codec="aac", logger=None)
            else:
                shutil.copy2(raw_path, out_path)
                
        except Exception as e:
            print(f"Error processing {raw_file}: {e}")

if __name__ == "__main__":
    standardize_videos()

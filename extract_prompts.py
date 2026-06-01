import glob
import os
import re

chapters_dir = "/Users/tylerhebert/.gemini/antigravity-ide/scratch/trailer-park-fantasies/chapters"
artifact_file = "/Users/tylerhebert/.gemini/antigravity-ide/brain/a6e4e306-be29-42ca-900c-768516132cd9/art_prompt_catalog.md"

chapter_files = sorted(glob.glob(os.path.join(chapters_dir, "ch_*.md")))

with open(artifact_file, "w") as out:
    out.write("# Graphic Novel Art Prompt Catalog\n\n")
    out.write("This document contains the extracted `[ART: ...]` descriptions from all chapters. You can use these as prompts for Midjourney, DALL-E, or other AI art generators.\n\n")
    
    for ch_file in chapter_files:
        ch_name = os.path.basename(ch_file).replace(".md", "")
        out.write(f"## {ch_name.upper()}\n\n")
        
        with open(ch_file, "r") as f:
            content = f.read()
            
            # Find PAGE and ART tags
            # We look for "PAGE X" optionally followed by newlines and then "[ART: ...]"
            # A simple way is to find all [ART: ...] and maybe just print them out sequentially, 
            # but getting the page number is better.
            
            matches = re.finditer(r'(PAGE\s+\d+)\s*\[ART:\s*(.*?)\]', content, re.DOTALL)
            count = 0
            for match in matches:
                page_text = match.group(1).strip()
                art_desc = match.group(2).strip().replace('\n', ' ')
                out.write(f"**{page_text}**\n> {art_desc}\n\n")
                count += 1
            
            if count == 0:
                # fallback if the regex didn't match perfectly, just find ART tags
                art_matches = re.finditer(r'\[ART:\s*(.*?)\]', content, re.DOTALL)
                for i, m in enumerate(art_matches):
                    art_desc = m.group(1).strip().replace('\n', ' ')
                    out.write(f"**Prompt {i+1}**\n> {art_desc}\n\n")

print(f"Generated catalog at {artifact_file}")

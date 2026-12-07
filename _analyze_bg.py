"""Analyze what happens to black clothing after bg removal at pixel level."""
import json
import numpy as np
from PIL import Image
from pathlib import Path

# SigLIP normalization
MEAN = np.array([0.5, 0.5, 0.5])
STD  = np.array([0.5, 0.5, 0.5])

def analyze_image(path, label=""):
    img = Image.open(path)
    has_alpha = img.mode == "RGBA"
    
    if has_alpha:
        arr = np.array(img)
        alpha = arr[:, :, 3]
        rgb = arr[:, :, :3]
        
        # Stats about transparency
        total_px = alpha.size
        transparent_px = (alpha == 0).sum()
        opaque_px = (alpha == 255).sum()
        semi_px = total_px - transparent_px - opaque_px
        
        print(f"\n{'='*60}")
        print(f"{label}: {path.name}")
        print(f"  Mode: {img.mode}, Size: {img.size}")
        print(f"  Total pixels: {total_px}")
        print(f"  Transparent (alpha=0): {transparent_px} ({100*transparent_px/total_px:.1f}%)")
        print(f"  Semi-transparent: {semi_px} ({100*semi_px/total_px:.1f}%)")
        print(f"  Opaque (alpha=255): {opaque_px} ({100*opaque_px/total_px:.1f}%)")
        
        # What color are transparent pixels when converted to RGB?
        # When PIL converts RGBA -> RGB, transparent pixels become... ?
        img_rgb = img.convert("RGB")
        rgb_arr = np.array(img_rgb)
        
        # Mean color of transparent region after RGB conversion
        if transparent_px > 0:
            trans_mask = alpha == 0
            trans_rgb = rgb_arr[trans_mask]
            print(f"\n  Transparent region after .convert('RGB'):")
            print(f"    Mean RGB: ({trans_rgb[:, 0].mean():.1f}, {trans_rgb[:, 1].mean():.1f}, {trans_rgb[:, 2].mean():.1f})")
            print(f"    → This is what becomes the 'background' after convert('RGB')")
        
        # Mean color of opaque region (the garment)
        if opaque_px > 0:
            opaque_mask = alpha == 255
            opaque_rgb = rgb_arr[opaque_mask]
            print(f"\n  Garment region (opaque):")
            print(f"    Mean RGB: ({opaque_rgb[:, 0].mean():.1f}, {opaque_rgb[:, 1].mean():.1f}, {opaque_rgb[:, 2].mean():.1f})")
        
        # Post-normalization values
        rgb_float = rgb_arr.astype(np.float32) / 255.0
        normalized = (rgb_float - MEAN) / STD
        
        if transparent_px > 0:
            trans_norm = normalized[trans_mask]
            print(f"\n  After SigLIP normalization:")
            print(f"    Transparent region mean: ({trans_norm[:, 0].mean():.3f}, {trans_norm[:, 1].mean():.3f}, {trans_norm[:, 2].mean():.3f})")
        
        if opaque_px > 0:
            opaque_norm = normalized[opaque_mask]
            print(f"    Garment region mean: ({opaque_norm[:, 0].mean():.3f}, {opaque_norm[:, 1].mean():.3f}, {opaque_norm[:, 2].mean():.3f})")
            
        print(f"\n    KEY INSIGHT: transparent -> black (0,0,0) after convert('RGB')")
        print(f"    After normalization: (0 - 0.5)/0.5 = -1.0")
        print(f"    Black garment after normalization → also ~-1.0")
        print(f"    Model CANNOT distinguish garment from transparent background!")
    else:
        img_rgb = img.convert("RGB")
        rgb_arr = np.array(img_rgb)
        print(f"\n{'='*60}")
        print(f"{label}: {path.name}")
        print(f"  Mode: {img.mode}, Size: {img.size}")
        print(f"  Mean RGB: ({rgb_arr[:,:,0].mean():.1f}, {rgb_arr[:,:,1].mean():.1f}, {rgb_arr[:,:,2].mean():.1f})")

# Analyze black clothing items
uncensored = Path("wardrobe_sample/uncensored")
original = Path("wardrobe_sample")

# Items that are likely black
black_items = ["IMG_0283", "IMG_0302", "IMG_0305", "IMG_0306", "IMG_0313", 
               "IMG_0315", "IMG_0317", "IMG_0318", "IMG_0319", "IMG_0321", "IMG_0322"]

for base in black_items:
    nobg_path = uncensored / f"{base}_nobg.png"
    orig_path = original / f"{base}.png"
    if not orig_path.exists():
        orig_path = original / f"{base}.jpg"
    
    if nobg_path.exists():
        analyze_image(nobg_path, "NO-BG")
    if orig_path.exists():
        analyze_image(orig_path, "ORIGINAL")

"""
JSON Creative Pipeline v2 — Converts a JSON creative blueprint to an image generation prompt.

Uses the 6-component prompt structure (composition-first ordering):
1. Composition + Camera
2. Subject + Action
3. Environment + Scene
4. Lighting
5. Style + Rendering
6. Details + Constraints

Usage:
    import json
    from json_to_prompt import json_to_image_prompt
    
    with open("creative.json") as f:
        blueprint = json.load(f)
    
    prompt = json_to_image_prompt(blueprint)
    # Feed prompt to coworker_text2im
"""

import json


def _flatten_lighting(lighting: dict) -> str:
    """Flatten a v2 lighting object (with nested key/fill/rim dicts) to string."""
    parts = []
    
    if lighting.get("type"):
        parts.append(lighting["type"])
    
    for light_name in ["key_light", "fill_light", "rim_light"]:
        light = lighting.get(light_name)
        if isinstance(light, dict):
            attrs = []
            for k in ["direction", "intensity", "quality", "temperature"]:
                if light.get(k):
                    attrs.append(light[k])
            if attrs:
                label = light_name.replace("_", " ").title()
                parts.append(f"{label}: {', '.join(attrs)}")
        elif isinstance(light, str) and light:
            label = light_name.replace("_", " ").title()
            parts.append(f"{label}: {light}")
    
    if lighting.get("contrast"):
        parts.append(f"Contrast: {lighting['contrast']}")
    if lighting.get("overall_mood"):
        parts.append(f"Mood: {lighting['overall_mood']}")
    
    return ". ".join(parts)


def json_to_image_prompt(blueprint: dict) -> str:
    """Convert a JSON creative blueprint into a flattened image generation prompt.
    
    Supports both v1 and v2 schema formats.
    """
    parts = []
    
    canvas = blueprint.get("canvas", {})
    meta = blueprint.get("meta", {})
    style = blueprint.get("style", {})
    scene = blueprint.get("scene", {})
    camera = blueprint.get("camera", {})
    lighting_top = blueprint.get("lighting", {})
    lighting_style = style.get("lighting", {})
    composition = blueprint.get("composition", {})
    subjects = blueprint.get("subjects", [])
    props = blueprint.get("props", [])
    text_overlays = blueprint.get("text_overlays", [])
    constraints = blueprint.get("constraints", {})
    
    # ── 1. COMPOSITION + CAMERA (locks in early during diffusion) ──
    comp_parts = []
    if composition.get("layout"):
        comp_parts.append(f"Layout: {composition['layout']}")
    if composition.get("focal_point"):
        comp_parts.append(f"Focal point: {composition['focal_point']}")
    if composition.get("rule_of_thirds"):
        comp_parts.append(f"Placement: {composition['rule_of_thirds']}")
    if composition.get("negative_space"):
        comp_parts.append(f"Negative space: {composition['negative_space']}")
    if composition.get("visual_flow"):
        comp_parts.append(f"Flow: {composition['visual_flow']}")
    
    # Camera (v2 has top-level camera object)
    cam_parts = []
    if camera.get("shot_type"):
        cam_parts.append(camera["shot_type"])
    if camera.get("lens"):
        cam_parts.append(camera["lens"])
    if camera.get("angle"):
        cam_parts.append(camera["angle"])
    if camera.get("depth_of_field"):
        cam_parts.append(f"DOF: {camera['depth_of_field']}")
    elif scene.get("depth_of_field"):
        cam_parts.append(f"DOF: {scene['depth_of_field']}")
    if camera.get("distance"):
        cam_parts.append(f"Distance: {camera['distance']}")
    
    # Fallback: v1 had camera in scene
    if not cam_parts:
        if scene.get("camera_angle"):
            cam_parts.append(f"Camera: {scene['camera_angle']}")
    
    # Canvas dimensions
    tech = []
    if canvas.get("width") and canvas.get("height"):
        tech.append(f"{canvas['width']}x{canvas['height']}")
    if meta.get("aspect_ratio"):
        tech.append(f"{meta['aspect_ratio']}")
    
    comp_str = ". ".join(comp_parts)
    cam_str = ". ".join(cam_parts)
    tech_str = ", ".join(tech)
    
    section = []
    if comp_str:
        section.append(comp_str)
    if cam_str:
        section.append(f"Camera: {cam_str}")
    if tech_str:
        section.append(tech_str)
    if section:
        parts.append(f"[COMPOSITION]: {'. '.join(section)}.")
    
    # ── 2. SUBJECT + ACTION ──
    for i, subj in enumerate(subjects):
        subj_parts = []
        if subj.get("description"):
            subj_parts.append(subj["description"])
        if subj.get("pose"):
            subj_parts.append(subj["pose"])
        if subj.get("expression"):
            subj_parts.append(f"Expression: {subj['expression']}")
        if subj.get("clothing"):
            subj_parts.append(f"Wearing: {subj['clothing']}")
        if subj.get("skin_lighting"):
            subj_parts.append(subj["skin_lighting"])
        pos = subj.get("position", {})
        if isinstance(pos, dict) and pos.get("scale"):
            subj_parts.append(f"Occupies {pos['scale']} of frame")
        if subj_parts:
            label = f"[SUBJECT {i+1}]" if len(subjects) > 1 else "[SUBJECT]"
            parts.append(f"{label}: {'. '.join(subj_parts)}.")
    
    # ── 3. ENVIRONMENT + SCENE ──
    scene_parts = []
    if scene.get("setting"):
        scene_parts.append(scene["setting"])
    if scene.get("environment_details"):
        if isinstance(scene["environment_details"], list):
            scene_parts.extend(scene["environment_details"])
        else:
            scene_parts.append(scene["environment_details"])
    if scene.get("time_of_day"):
        scene_parts.append(f"Time: {scene['time_of_day']}")
    if scene.get("weather"):
        scene_parts.append(f"Weather: {scene['weather']}")
    if scene.get("atmosphere"):
        scene_parts.append(f"Atmosphere: {scene['atmosphere']}")
    if scene_parts:
        parts.append(f"[ENVIRONMENT]: {'. '.join(scene_parts)}.")
    
    # ── 4. LIGHTING ──
    if isinstance(lighting_top, dict) and lighting_top:
        light_str = _flatten_lighting(lighting_top)
        if light_str:
            parts.append(f"[LIGHTING]: {light_str}.")
    elif isinstance(lighting_style, dict) and lighting_style:
        light_str = _flatten_lighting(lighting_style)
        if light_str:
            parts.append(f"[LIGHTING]: {light_str}.")
    elif isinstance(lighting_style, str) and lighting_style:
        parts.append(f"[LIGHTING]: {lighting_style}.")
    
    # ── 5. STYLE + RENDERING ──
    style_parts = []
    if style.get("rendering"):
        style_parts.append(style["rendering"])
    if style.get("mood"):
        style_parts.append(f"Mood: {style['mood']}")
    
    palette = style.get("color_palette", {})
    if palette:
        color_strs = []
        for key, val in palette.items():
            if val and val != "null":
                label = key.replace("_", " ").title()
                color_strs.append(f"{label}: {val}")
        if color_strs:
            style_parts.append(f"Colors: {', '.join(color_strs)}")
    
    if style_parts:
        parts.append(f"[STYLE]: {'. '.join(style_parts)}.")
    
    # ── 6. DETAILS + CONSTRAINTS ──
    detail_parts = []
    
    # Props
    if props:
        prop_strs = []
        for prop in props:
            desc = prop.get("description", "")
            pos = prop.get("position", "")
            prop_strs.append(f"{desc} ({pos})" if pos else desc)
        detail_parts.append(f"Props: {'. '.join(prop_strs)}")
    
    # Text overlays
    if text_overlays:
        text_strs = []
        for overlay in text_overlays:
            content = overlay.get("content", "")
            typo = overlay.get("typography", {})
            pos = overlay.get("position", {})
            
            desc = [f'"{content}"']
            
            if typo.get("font"):
                desc.append(f"in {typo['font']}")
            if typo.get("weight"):
                weight_name = {
                    100: "thin", 200: "extra light", 300: "light", 400: "regular",
                    500: "medium", 600: "semi-bold", 700: "bold", 800: "extra bold",
                    900: "black"
                }.get(typo["weight"], str(typo["weight"]))
                desc.append(f"{weight_name}")
            if typo.get("color"):
                color = typo["color"]
                name = {
                    "#FFFFFF": "white", "#000000": "black",
                    "[your brand color]": "blue ([your brand color])", "#EF4444": "red", "#22C55E": "green"
                }.get(color, color)
                desc.append(f"in {name}")
            if typo.get("size"):
                desc.append(f"at {typo['size']}")
            
            if isinstance(pos, dict):
                pos_parts = []
                if pos.get("vertical"):
                    pos_parts.append(pos["vertical"])
                if pos.get("horizontal"):
                    pos_parts.append(pos["horizontal"])
                if pos_parts:
                    desc.append(f"positioned {', '.join(pos_parts)}")
            
            text_strs.append(" ".join(desc))
        detail_parts.append(f"Text: {'. '.join(text_strs)}")
    
    # Constraints / avoid
    avoid = constraints.get("avoid_elements", [])
    if avoid:
        detail_parts.append(f"Avoid: {', '.join(avoid)}")
    
    if detail_parts:
        parts.append(f"[DETAILS]: {'. '.join(detail_parts)}.")
    
    return "\n\n".join(parts)


def apply_fix(blueprint: dict, fix_path: str, new_value) -> dict:
    """Apply a surgical fix to the JSON blueprint.
    
    Args:
        blueprint: The full JSON blueprint
        fix_path: Dot-notation path like "subjects[0].expression" or "lighting.key_light.direction"
        new_value: The new value to set
    
    Returns:
        Updated blueprint (mutated in place)
    """
    import re
    
    parts = re.split(r'\.(?![^\[]*\])', fix_path)
    obj = blueprint
    
    for i, part in enumerate(parts[:-1]):
        match = re.match(r'(\w+)\[(\d+)\]', part)
        if match:
            key, idx = match.group(1), int(match.group(2))
            obj = obj[key][idx]
        else:
            if part not in obj:
                obj[part] = {}
            obj = obj[part]
    
    final = parts[-1]
    match = re.match(r'(\w+)\[(\d+)\]', final)
    if match:
        key, idx = match.group(1), int(match.group(2))
        obj[key][idx] = new_value
    else:
        obj[final] = new_value
    
    return blueprint


if __name__ == "__main__":
    # v2 example with full schema
    example = {
        "meta": {"id": "IMG-001", "aspect_ratio": "4:5"},
        "canvas": {"width": 1080, "height": 1350},
        "style": {
            "rendering": "Warm 3D Pixar-quality animation, soft studio lighting, expressive features",
            "color_palette": {
                "primary_bg": "#000000",
                "accent": "[your brand color]",
                "text_primary": "#FFFFFF"
            },
            "mood": "aspirational, premium"
        },
        "scene": {
            "setting": "Modern home office",
            "environment_details": ["Floor-to-ceiling windows", "Clean desk with laptop"],
            "time_of_day": "golden hour",
            "atmosphere": "peaceful, successful"
        },
        "camera": {
            "angle": "slightly below eye level, looking up (power position)",
            "shot_type": "medium close-up",
            "lens": "85mm equivalent",
            "depth_of_field": "f/2.8, subject sharp, background blurred",
            "distance": "medium"
        },
        "lighting": {
            "type": "three-point studio",
            "key_light": {
                "direction": "upper right, 45 degrees",
                "intensity": "bright",
                "quality": "soft, diffused",
                "temperature": "warm"
            },
            "fill_light": {
                "direction": "left",
                "intensity": "low",
                "quality": "ambient",
                "temperature": "cool blue"
            },
            "rim_light": {
                "direction": "behind subject",
                "intensity": "subtle",
                "quality": "hard edge",
                "temperature": "neutral"
            },
            "contrast": "medium-high",
            "overall_mood": "warm, inviting, premium"
        },
        "subjects": [{
            "description": "Male coach, early 30s, athletic build, well-groomed",
            "pose": "Leaned back in chair, one arm on armrest, completely relaxed",
            "expression": "Calm confidence, knowing smile, direct eye contact",
            "clothing": "Fitted black crew neck t-shirt, clean modern watch",
            "skin_lighting": "Warm golden light catching face",
            "position": {"scale": "0.6 of frame height"}
        }],
        "props": [
            {"description": "MacBook Pro showing green metrics", "position": "on desk left"},
            {"description": "iPhone with DM notifications", "position": "desk right"}
        ],
        "text_overlays": [{
            "content": "I DELETED MY SALES TEAM",
            "position": {"vertical": "top 15%", "horizontal": "center"},
            "typography": {
                "font": "[your brand font]",
                "weight": 700,
                "size": "48px",
                "color": "#FFFFFF"
            }
        }],
        "composition": {
            "focal_point": "Subject's face and confident expression",
            "layout": "Text in top quarter, subject center-bottom two-thirds",
            "rule_of_thirds": "Subject centered, eyes at top-third horizontal",
            "negative_space": "Top 25% reserved for text overlays",
            "visual_flow": "Headline → subject face → props"
        },
        "constraints": {
            "avoid_elements": ["corporate environments", "ties", "suits", "gold accents"]
        }
    }
    
    prompt = json_to_image_prompt(example)
    print("=== v2 GENERATED PROMPT ===\n")
    print(prompt)
    print(f"\n=== LENGTH: {len(prompt)} chars ===")

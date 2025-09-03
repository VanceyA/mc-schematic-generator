import os
import math
import shutil
import json
from PIL import Image
import requests
import io

# ------------------------------
# ULTIMATE MINECRAFT BLOCK PALETTE
# ------------------------------
ULTIMATE_PALETTE = {
    # Basic blocks
    "minecraft:stone": (125, 125, 125),
    "minecraft:granite": (154, 105, 79),
    "minecraft:polished_granite": (154, 105, 79),
    "minecraft:diorite": (188, 188, 188),
    "minecraft:polished_diorite": (188, 188, 188),
    "minecraft:andesite": (132, 135, 133),
    "minecraft:polished_andesite": (132, 135, 133),
    "minecraft:deepslate": (100, 100, 100),
    "minecraft:cobbled_deepslate": (85, 85, 85),
    "minecraft:polished_deepslate": (70, 70, 70),
    "minecraft:calcite": (233, 233, 233),
    "minecraft:tuff": (108, 109, 102),
    "minecraft:dripstone_block": (134, 119, 107),
    
    # Dirt and grass
    "minecraft:dirt": (134, 96, 67),
    "minecraft:grass_block": (91, 118, 59),
    "minecraft:podzol": (129, 86, 49),
    "minecraft:mycelium": (112, 81, 91),
    "minecraft:dirt_path": (158, 128, 77),
    "minecraft:farmland": (95, 58, 30),
    "minecraft:rooted_dirt": (125, 85, 54),
    "minecraft:mud": (42, 52, 64),
    "minecraft:muddy_mangrove_roots": (64, 46, 39),
    
    # Sand and gravel
    "minecraft:sand": (220, 208, 158),
    "minecraft:red_sand": (180, 90, 55),
    "minecraft:gravel": (130, 130, 130),
    "minecraft:suspicious_sand": (206, 194, 146),
    "minecraft:suspicious_gravel": (118, 118, 118),
    
    # Wood - Oak
    "minecraft:oak_log": (102, 81, 51),
    "minecraft:oak_wood": (102, 81, 51),
    "minecraft:stripped_oak_log": (178, 132, 85),
    "minecraft:stripped_oak_wood": (178, 132, 85),
    "minecraft:oak_planks": (162, 130, 78),
    "minecraft:oak_stairs": (162, 130, 78),
    "minecraft:oak_slab": (162, 130, 78),
    "minecraft:oak_fence": (162, 130, 78),
    "minecraft:oak_pressure_plate": (162, 130, 78),
    "minecraft:oak_button": (162, 130, 78),
    
    # Wood - Spruce
    "minecraft:spruce_log": (58, 42, 23),
    "minecraft:spruce_wood": (58, 42, 23),
    "minecraft:stripped_spruce_log": (115, 89, 52),
    "minecraft:stripped_spruce_wood": (115, 89, 52),
    "minecraft:spruce_planks": (114, 84, 48),
    "minecraft:spruce_stairs": (114, 84, 48),
    "minecraft:spruce_slab": (114, 84, 48),
    "minecraft:spruce_fence": (114, 84, 48),
    
    # Wood - Birch
    "minecraft:birch_log": (216, 216, 216),
    "minecraft:birch_wood": (216, 216, 216),
    "minecraft:stripped_birch_log": (196, 176, 118),
    "minecraft:stripped_birch_wood": (196, 176, 118),
    "minecraft:birch_planks": (196, 176, 118),
    "minecraft:birch_stairs": (196, 176, 118),
    "minecraft:birch_slab": (196, 176, 118),
    "minecraft:birch_fence": (196, 176, 118),
    
    # Wood - Jungle
    "minecraft:jungle_log": (89, 67, 26),
    "minecraft:jungle_wood": (89, 67, 26),
    "minecraft:stripped_jungle_log": (171, 132, 84),
    "minecraft:stripped_jungle_wood": (171, 132, 84),
    "minecraft:jungle_planks": (160, 115, 80),
    "minecraft:jungle_stairs": (160, 115, 80),
    "minecraft:jungle_slab": (160, 115, 80),
    "minecraft:jungle_fence": (160, 115, 80),
    
    # Wood - Acacia
    "minecraft:acacia_log": (102, 102, 102),
    "minecraft:acacia_wood": (102, 102, 102),
    "minecraft:stripped_acacia_log": (174, 92, 59),
    "minecraft:stripped_acacia_wood": (174, 92, 59),
    "minecraft:acacia_planks": (168, 90, 50),
    "minecraft:acacia_stairs": (168, 90, 50),
    "minecraft:acacia_slab": (168, 90, 50),
    "minecraft:acacia_fence": (168, 90, 50),
    
    # Wood - Dark Oak
    "minecraft:dark_oak_log": (64, 41, 23),
    "minecraft:dark_oak_wood": (64, 41, 23),
    "minecraft:stripped_dark_oak_log": (114, 74, 42),
    "minecraft:stripped_dark_oak_wood": (114, 74, 42),
    "minecraft:dark_oak_planks": (66, 43, 20),
    "minecraft:dark_oak_stairs": (66, 43, 20),
    "minecraft:dark_oak_slab": (66, 43, 20),
    "minecraft:dark_oak_fence": (66, 43, 20),
    
    # Concrete
    "minecraft:white_concrete": (207, 213, 214),
    "minecraft:light_gray_concrete": (125, 125, 115),
    "minecraft:gray_concrete": (54, 57, 61),
    "minecraft:black_concrete": (8, 10, 15),
    "minecraft:brown_concrete": (96, 60, 32),
    "minecraft:red_concrete": (142, 33, 33),
    "minecraft:orange_concrete": (224, 97, 1),
    "minecraft:yellow_concrete": (240, 175, 21),
    "minecraft:lime_concrete": (94, 169, 24),
    "minecraft:green_concrete": (73, 91, 36),
    "minecraft:cyan_concrete": (21, 119, 136),
    "minecraft:light_blue_concrete": (36, 137, 199),
    "minecraft:blue_concrete": (45, 47, 143),
    "minecraft:purple_concrete": (100, 32, 156),
    "minecraft:magenta_concrete": (169, 48, 159),
    "minecraft:pink_concrete": (213, 101, 142),
    
    # Wool
    "minecraft:white_wool": (233, 236, 236),
    "minecraft:light_gray_wool": (142, 142, 134),
    "minecraft:gray_wool": (62, 68, 71),
    "minecraft:black_wool": (21, 21, 26),
    "minecraft:brown_wool": (114, 71, 40),
    "minecraft:red_wool": (160, 39, 34),
    "minecraft:orange_wool": (240, 118, 19),
    "minecraft:yellow_wool": (248, 197, 39),
    "minecraft:lime_wool": (112, 185, 25),
    "minecraft:green_wool": (84, 109, 27),
    "minecraft:cyan_wool": (21, 137, 145),
    "minecraft:light_blue_wool": (58, 175, 217),
    "minecraft:blue_wool": (53, 57, 157),
    "minecraft:purple_wool": (121, 42, 172),
    "minecraft:magenta_wool": (189, 68, 179),
    "minecraft:pink_wool": (237, 141, 172),
    
    # Terracotta
    "minecraft:terracotta": (152, 94, 67),
    "minecraft:white_terracotta": (209, 178, 161),
    "minecraft:light_gray_terracotta": (135, 107, 98),
    "minecraft:gray_terracotta": (87, 61, 53),
    "minecraft:black_terracotta": (37, 22, 16),
    "minecraft:brown_terracotta": (77, 51, 36),
    "minecraft:red_terracotta": (143, 61, 46),
    "minecraft:orange_terracotta": (161, 83, 37),
    "minecraft:yellow_terracotta": (186, 133, 36),
    "minecraft:lime_terracotta": (103, 117, 53),
    "minecraft:green_terracotta": (76, 83, 42),
    "minecraft:cyan_terracotta": (86, 91, 91),
    "minecraft:light_blue_terracotta": (113, 108, 137),
    "minecraft:blue_terracotta": (74, 60, 91),
    "minecraft:purple_terracotta": (118, 70, 86),
    "minecraft:magenta_terracotta": (149, 87, 108),
    "minecraft:pink_terracotta": (161, 78, 78),
    
    # Stone variants
    "minecraft:cobblestone": (127, 127, 127),
    "minecraft:cobblestone_stairs": (127, 127, 127),
    "minecraft:cobblestone_slab": (127, 127, 127),
    "minecraft:cobblestone_wall": (127, 127, 127),
    "minecraft:mossy_cobblestone": (90, 108, 90),
    "minecraft:mossy_cobblestone_stairs": (90, 108, 90),
    "minecraft:mossy_cobblestone_slab": (90, 108, 90),
    "minecraft:mossy_cobblestone_wall": (90, 108, 90),
    "minecraft:stone_bricks": (123, 123, 123),
    "minecraft:stone_brick_stairs": (123, 123, 123),
    "minecraft:stone_brick_slab": (123, 123, 123),
    "minecraft:stone_brick_wall": (123, 123, 123),
    "minecraft:mossy_stone_bricks": (115, 121, 105),
    "minecraft:mossy_stone_brick_stairs": (115, 121, 105),
    "minecraft:mossy_stone_brick_slab": (115, 121, 105),
    "minecraft:mossy_stone_brick_wall": (115, 121, 105),
    "minecraft:cracked_stone_bricks": (107, 107, 107),
    "minecraft:chiseled_stone_bricks": (106, 106, 106),
    
    # Sandstone
    "minecraft:sandstone": (218, 210, 158),
    "minecraft:sandstone_stairs": (218, 210, 158),
    "minecraft:sandstone_slab": (218, 210, 158),
    "minecraft:sandstone_wall": (218, 210, 158),
    "minecraft:chiseled_sandstone": (218, 210, 158),
    "minecraft:cut_sandstone": (218, 210, 158),
    "minecraft:cut_sandstone_slab": (218, 210, 158),
    "minecraft:smooth_sandstone": (218, 210, 158),
    "minecraft:smooth_sandstone_stairs": (218, 210, 158),
    "minecraft:smooth_sandstone_slab": (218, 210, 158),
    "minecraft:red_sandstone": (186, 99, 56),
    "minecraft:red_sandstone_stairs": (186, 99, 56),
    "minecraft:red_sandstone_slab": (186, 99, 56),
    "minecraft:red_sandstone_wall": (186, 99, 56),
    "minecraft:chiseled_red_sandstone": (186, 99, 56),
    "minecraft:cut_red_sandstone": (186, 99, 56),
    "minecraft:cut_red_sandstone_slab": (186, 99, 56),
    "minecraft:smooth_red_sandstone": (186, 99, 56),
    "minecraft:smooth_red_sandstone_stairs": (186, 99, 56),
    "minecraft:smooth_red_sandstone_slab": (186, 99, 56),
    
    # Prismarine
    "minecraft:prismarine": (99, 156, 151),
    "minecraft:prismarine_stairs": (99, 156, 151),
    "minecraft:prismarine_slab": (99, 156, 151),
    "minecraft:prismarine_wall": (99, 156, 151),
    "minecraft:prismarine_bricks": (99, 156, 151),
    "minecraft:prismarine_brick_stairs": (99, 156, 151),
    "minecraft:prismarine_brick_slab": (99, 156, 151),
    "minecraft:dark_prismarine": (52, 90, 91),
    "minecraft:dark_prismarine_stairs": (52, 90, 91),
    "minecraft:dark_prismarine_slab": (52, 90, 91),
    
    # Nether blocks
    "minecraft:netherrack": (97, 38, 38),
    "minecraft:nether_bricks": (44, 21, 26),
    "minecraft:nether_brick_stairs": (44, 21, 26),
    "minecraft:nether_brick_slab": (44, 21, 26),
    "minecraft:nether_brick_wall": (44, 21, 26),
    "minecraft:nether_brick_fence": (44, 21, 26),
    "minecraft:red_nether_bricks": (69, 7, 9),
    "minecraft:red_nether_brick_stairs": (69, 7, 9),
    "minecraft:red_nether_brick_slab": (69, 7, 9),
    "minecraft:red_nether_brick_wall": (69, 7, 9),
    "minecraft:blackstone": (42, 39, 40),
    "minecraft:blackstone_stairs": (42, 39, 40),
    "minecraft:blackstone_slab": (42, 39, 40),
    "minecraft:blackstone_wall": (42, 39, 40),
    "minecraft:polished_blackstone": (54, 50, 52),
    "minecraft:polished_blackstone_stairs": (54, 50, 52),
    "minecraft:polished_blackstone_slab": (54, 50, 52),
    "minecraft:polished_blackstone_wall": (54, 50, 52),
    "minecraft:polished_blackstone_bricks": (42, 39, 43),
    "minecraft:polished_blackstone_brick_stairs": (42, 39, 43),
    "minecraft:polished_blackstone_brick_slab": (42, 39, 43),
    "minecraft:polished_blackstone_brick_wall": (42, 39, 43),
    
    # End blocks
    "minecraft:end_stone": (221, 223, 165),
    "minecraft:end_stone_bricks": (218, 220, 158),
    "minecraft:end_stone_brick_stairs": (218, 220, 158),
    "minecraft:end_stone_brick_slab": (218, 220, 158),
    "minecraft:end_stone_brick_wall": (218, 220, 158),
    "minecraft:purpur_block": (169, 125, 169),
    "minecraft:purpur_stairs": (169, 125, 169),
    "minecraft:purpur_slab": (169, 125, 169),
    "minecraft:purpur_pillar": (169, 125, 169),
    
    # Quartz
    "minecraft:quartz_block": (235, 229, 222),
    "minecraft:quartz_stairs": (235, 229, 222),
    "minecraft:quartz_slab": (235, 229, 222),
    "minecraft:chiseled_quartz_block": (235, 229, 222),
    "minecraft:quartz_pillar": (235, 229, 222),
    "minecraft:smooth_quartz": (235, 229, 222),
    "minecraft:smooth_quartz_stairs": (235, 229, 222),
    "minecraft:smooth_quartz_slab": (235, 229, 222),
    
    # Copper
    "minecraft:copper_block": (191, 106, 80),
    "minecraft:cut_copper": (191, 106, 80),
    "minecraft:cut_copper_stairs": (191, 106, 80),
    "minecraft:cut_copper_slab": (191, 106, 80),
    "minecraft:exposed_copper": (161, 125, 103),
    "minecraft:exposed_cut_copper": (161, 125, 103),
    "minecraft:exposed_cut_copper_stairs": (161, 125, 103),
    "minecraft:exposed_cut_copper_slab": (161, 125, 103),
    "minecraft:weathered_copper": (108, 153, 110),
    "minecraft:weathered_cut_copper": (108, 153, 110),
    "minecraft:weathered_cut_copper_stairs": (108, 153, 110),
    "minecraft:weathered_cut_copper_slab": (108, 153, 110),
    "minecraft:oxidized_copper": (82, 129, 104),
    "minecraft:oxidized_cut_copper": (82, 129, 104),
    "minecraft:oxidized_cut_copper_stairs": (82, 129, 104),
    "minecraft:oxidized_cut_copper_slab": (82, 129, 104),
}

def color_distance(rgb1, rgb2):
    """Calculate perceptual color distance"""
    r1, g1, b1 = rgb1
    r2, g2, b2 = rgb2
    return math.sqrt(2*(r1-r2)**2 + 4*(g1-g2)**2 + 3*(b1-b2)**2)

def closest_block(rgb):
    """Find closest block using advanced color matching"""
    best_block = None
    best_dist = float("inf")
    for block, block_rgb in ULTIMATE_PALETTE.items():
        dist = color_distance(rgb, block_rgb)
        if dist < best_dist:
            best_dist = dist
            best_block = block
    return best_block

def generate_all_formats(username, img_url, size=64, depth=3, formats=['datapack']):
    """Generate pixel art in multiple formats using the same block mapping"""
    
    print(f"🚀 Generating {username}'s pixel art in {len(formats)} formats...")
    print(f"📦 Using {len(ULTIMATE_PALETTE)} different Minecraft blocks!")
    print(f"📏 Size: {size}x{size}, Depth: {depth} layers")
    print(f"🎯 Formats: {', '.join(formats)}")
    
    results = {}
    
    if 'datapack' in formats:
        print("\n📁 Generating datapack...")
        generate_builder_art(username, img_url, size, depth)
        results['datapack'] = f"builder_pack/data/builder/function/{username}_build.mcfunction"
    
    print(f"\n✅ All formats generated successfully!")
    print("📋 Generated files:")
    for format_type, path in results.items():
        print(f"   • {format_type.title()}: {path}")
    
    return results

def generate_builder_art(username, img_url, size=64, depth=3, out_dir="builder_pack", world_name="FollowerPFPs"):
    """Generate vertical pixel art using ALL Minecraft blocks with multi-layer depth"""
    
    print(f"🏗️  Building ultimate vertical pixel art for {username}...")
    print(f"📦 Using {len(ULTIMATE_PALETTE)} different Minecraft blocks!")
    print(f"📏 Size: {size}x{size}, Depth: {depth} layers")
    
    # Load gallery state
    gallery_state = load_gallery_state()
    
    # Download and process image
    os.makedirs("pfps", exist_ok=True)
    img_path = f"pfps/{username}.png"
    
    if img_url.startswith('http'):
        response = requests.get(img_url)
        img_data = io.BytesIO(response.content)
        img = Image.open(img_data).convert("RGB")
    else:
        img = Image.open(img_url).convert("RGB")
    
    img = img.resize((size, size), Image.NEAREST)
    
    # Get gallery position
    base_x, base_z = get_next_gallery_position(gallery_state, size)
    base_y = -60  # Build vertically starting at Y=-60
    
    build_cmds = []
    
    # Analyze blocks that will be used
    block_usage = {}
    
    print("🎨 Analyzing image and selecting blocks...")
    
    # Generate build commands for vertical pixel art with depth
    for img_y in range(img.height):
        for img_x in range(img.width):
            pixel = img.getpixel((img_x, img_y))
            block = closest_block(pixel)
            
            # Track block usage
            if block not in block_usage:
                block_usage[block] = 0
            block_usage[block] += depth  # Count blocks for all depth layers
            
            # Calculate world position (vertical build) - flip Y to fix upside-down
            world_x = base_x + img_x
            world_y = base_y + (img.height - 1 - img_y)  # Flip Y coordinate to fix orientation
            world_z = base_z
            
            # Place blocks with depth (multiple Z layers)
            for d in range(depth):
                build_cmds.append(f"setblock {world_x} {world_y} {world_z + d} {block}")
    
    # Show block usage statistics
    print(f"\n🧱 Block Usage Analysis (Top 10):")
    sorted_blocks = sorted(block_usage.items(), key=lambda x: x[1], reverse=True)
    total_pixels = size * size
    for block, count in sorted_blocks[:10]:
        block_name = block.replace("minecraft:", "").replace("_", " ").title()
        percentage = (count / (total_pixels * depth)) * 100
        print(f"   • {block_name}: {count} blocks ({percentage:.1f}%)")
    
    print(f"\n📊 Total unique blocks used: {len(block_usage)}/{len(ULTIMATE_PALETTE)}")
    print(f"🏗️  Total blocks placed: {len(build_cmds)} ({size}x{size}x{depth})")
    
    # Update gallery state
    new_artwork = {
        "username": username,
        "x": base_x,
        "z": base_z,
        "size": size,
        "blocks_used": len(block_usage),
        "total_blocks": len(build_cmds),
        "timestamp": __import__('datetime').datetime.now().isoformat()
    }
    gallery_state["artworks"].append(new_artwork)
    save_gallery_state(gallery_state)
    
    # Create builder datapack
    datapack_path = os.path.join(out_dir, "data", "builder", "function")
    os.makedirs(datapack_path, exist_ok=True)
    
    # Create pack.mcmeta
    pack_mcmeta_path = os.path.join(out_dir, "pack.mcmeta")
    pack_mcmeta_content = """{
    "pack": {
        "pack_format": 15,
        "description": "Ultimate Builder - All Minecraft Blocks Pixel Art"
    }
}"""
    with open(pack_mcmeta_path, "w") as f:
        f.write(pack_mcmeta_content)
    
    # Write single build function
    with open(os.path.join(datapack_path, f"{username}_build.mcfunction"), "w") as f:
        f.write("\n".join(build_cmds))
    
    # Try to deploy to Minecraft world
    world_datapack_path = get_minecraft_world_path(world_name)
    if world_datapack_path:
        target_datapack_path = os.path.join(world_datapack_path, out_dir)
        
        if os.path.exists(target_datapack_path):
            shutil.rmtree(target_datapack_path)
        
        shutil.copytree(out_dir, target_datapack_path)
        print(f"\n✅ Ultimate vertical builder art generated and deployed!")
        print(f"📍 Gallery position: X={base_x}, Y={base_y}, Z={base_z}")
        print(f"📏 Dimensions: {size}x{size}x{depth} (WxHxD)")
        print(f"🎮 Use '/reload' then '/function builder:{username}_build'")
        print(f"📦 Built with {len(build_cmds)} blocks using {len(block_usage)} different block types!")
    else:
        print(f"\n✅ Ultimate vertical builder art generated locally!")
        print(f"📁 Datapack saved in '{out_dir}'")
        print(f"📍 Gallery position: X={base_x}, Y={base_y}, Z={base_z}")
        print(f"📏 Dimensions: {size}x{size}x{depth} (WxHxD)")

# Helper functions
def get_minecraft_world_path(world_name):
    appdata = os.environ.get('APPDATA', '')
    possible_paths = [
        os.path.join(appdata, '.minecraft', 'saves', world_name, 'datapacks'),
        os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', '.minecraft', 'saves', world_name, 'datapacks'),
        os.path.join('C:', 'Users', os.environ.get('USERNAME', ''), 'AppData', 'Roaming', '.minecraft', 'saves', world_name, 'datapacks')
    ]
    for path in possible_paths:
        if os.path.exists(path):
            return path
    return None

def load_gallery_state(gallery_file="gallery_state.json"):
    if os.path.exists(gallery_file):
        with open(gallery_file, 'r') as f:
            return json.load(f)
    return {"artworks": [], "next_position": {"x": 0, "z": 0}, "size": 32, "spacing": 4}

def save_gallery_state(state, gallery_file="gallery_state.json"):
    with open(gallery_file, 'w') as f:
        json.dump(state, f, indent=2)

def get_next_gallery_position(state, size=32):
    spacing = state.get("spacing", 4)
    width = size + spacing
    if not state["artworks"]:
        return 0, 0
    last_artwork = state["artworks"][-1]
    last_x, last_z = last_artwork["x"], last_artwork["z"]
    artworks_in_row = len([art for art in state["artworks"] if art["z"] == last_z])
    if artworks_in_row >= 10:
        return 0, last_z + width
    else:
        return last_x + width, last_z

def show_palette_stats():
    """Show statistics about the ultimate palette"""
    categories = {
        "Wood": 0, "Stone": 0, "Concrete": 0, "Wool": 0, 
        "Terracotta": 0, "Nether": 0, "End": 0, "Other": 0
    }
    
    for block in ULTIMATE_PALETTE.keys():
        if any(wood in block for wood in ["oak", "spruce", "birch", "jungle", "acacia", "dark_oak"]):
            categories["Wood"] += 1
        elif any(stone in block for stone in ["stone", "cobble", "brick", "sandstone", "prismarine"]):
            categories["Stone"] += 1
        elif "concrete" in block:
            categories["Concrete"] += 1
        elif "wool" in block:
            categories["Wool"] += 1
        elif "terracotta" in block:
            categories["Terracotta"] += 1
        elif any(nether in block for nether in ["nether", "blackstone"]):
            categories["Nether"] += 1
        elif any(end in block for end in ["end_", "purpur"]):
            categories["End"] += 1
        else:
            categories["Other"] += 1
    
    print("\n" + "="*50)
    print("    ULTIMATE MINECRAFT BUILDER PALETTE")
    print("="*50)
    for category, count in categories.items():
        print(f"🧱 {category}: {count} blocks")
    print(f"\n📦 Total blocks: {len(ULTIMATE_PALETTE)}")
    print("="*50 + "\n")

if __name__ == "__main__":
    print("🚀 Ultimate Minecraft Builder")
    print("Using ALL building blocks for maximum detail!")
    print("Generates Minecraft datapacks with text commands!")
    
    show_palette_stats()
    
    # Test with example - generate all formats
    test_username = "shisna"
    test_img_url = "https://cdn.discordapp.com/attachments/780616063620349982/1409702985302282270/ReidJackV2.png?ex=68b83af6&is=68b6e976&hm=fbd97458c5f10f6c217f8276f133b8f856164746d1bb6c2567908802c40192ae&"
    
    # Generate all formats using the same block mapping
    results = generate_all_formats(test_username, test_img_url, size=64, depth=1, formats=['datapack'])
    
    print(f"\n🎉 Example generation complete!")
    print(f"📁 Check the 'builder_pack' folder for your datapack")
    print(f"🎮 Copy to your Minecraft world's datapacks folder and use /reload")

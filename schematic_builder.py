import requests
from io import BytesIO
from PIL import Image
import litemapy
from litemapy import Schematic, Region, BlockState
import nbtlib
from nbtlib import tag
import math
import os
import gzip

# ---- Your Ultimate Palette ----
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


# ---- Helpers ----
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

def image_to_blocks(img, size=64):
    """Convert PIL image -> block dict using exact same logic as ultimate_builder."""
    # Use exact same image processing as ultimate_builder
    img = img.convert("RGB")
    img = img.resize((size, size), Image.NEAREST)  # Use NEAREST like ultimate_builder
    
    blocks = {}
    width, height = img.size
    
    # Use same pixel processing loop as ultimate_builder
    for img_y in range(img.height):
        for img_x in range(img.width):
            pixel = img.getpixel((img_x, img_y))
            block = closest_block(pixel)
            
            # Same Y-flip logic as ultimate_builder: (img.height - 1 - img_y)
            # Place flat at z=0
            blocks[(img_x, img.height - 1 - img_y, 0)] = block
    
    return blocks, width, height, 1

def export_schem(blocks, size, filename="output.schem"):
    """Export block dict to WorldEdit .schem format."""
    width, height, length = size

    # Create block palette
    palette = {}
    next_id = 0
    block_ids = []
    
    for y in range(height):
        for z in range(length):
            for x in range(width):
                block = blocks.get((x, y, z), "minecraft:air")
                if block not in palette:
                    palette[block] = next_id
                    next_id += 1
                block_ids.append(palette[block])
    
    # Encode block IDs as varints (variable-length integers)
    def encode_varint(value):
        """Encode an integer as a varint (variable-length integer)"""
        result = []
        while value >= 0x80:
            result.append((value & 0x7F) | 0x80)
            value >>= 7
        result.append(value & 0x7F)
        return result
    
    # Convert block IDs to varint byte array
    varint_data = []
    for block_id in block_ids:
        varint_data.extend(encode_varint(block_id))

    # Build WorldEdit .schem NBT structure (Sponge v3 format)
    schematic = nbtlib.File({
        "Schematic": tag.Compound({
            "Version": tag.Int(3),
            "DataVersion": tag.Int(3955),  # MC 1.21.8
            "Width": tag.Short(width),
            "Height": tag.Short(height),
            "Length": tag.Short(length),
            "Metadata": tag.Compound({
                "Name": tag.String("Pixel Art"),
                "Author": tag.String("Ultimate Builder"),
            }),
            "Blocks": tag.Compound({
                "Palette": tag.Compound({k: tag.Int(v) for k, v in palette.items()}),
                "Data": tag.ByteArray(varint_data),
                "BlockEntities": tag.List([]),  # Empty list for block entities
            }),
        })
    })

    # Save with GZIP compression for WorldEdit compatibility
    import tempfile
    import shutil
    
    # Save to temporary file first, then compress
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_filename = temp_file.name
    
    schematic.save(temp_filename)
    
    # Compress the temporary file to final destination
    with open(temp_filename, 'rb') as f_in:
        with gzip.open(filename, 'wb') as f_out:
            shutil.copyfileobj(f_in, f_out)
    
    # Clean up temporary file
    import os
    os.unlink(temp_filename)
    
    print(f"Saved WorldEdit schematic to {filename}")

def export_litematic(blocks, size, filename="output.litematic"):
    """Export block dict to proper Litematica format using litemapy library."""
    width, height, length = size
    
    # Create a new schematic
    schem = Schematic(name="Pixel Art", author="Ultimate Builder", description="Generated pixel art")
    
    # Create a region
    region = schem.regions["main"] = Region(0, 0, 0, width, height, length)
    
    # Fill the region with blocks using BlockState objects
    for y in range(height):
        for z in range(length):
            for x in range(width):
                block_name = blocks.get((x, y, z), "minecraft:air")
                # Create BlockState object from block name
                block_state = BlockState(block_name)
                region[x, y, z] = block_state
    
    # Save the schematic
    schem.save(filename)
    print(f"Saved Litematica schematic to {filename}")

def export_both_formats(blocks, size, base_filename):
    """Export to both .schem and .litematic formats"""
    schem_file = base_filename + ".schem"
    litematic_file = base_filename + ".litematic"
    
    export_schem(blocks, size, schem_file)
    export_litematic(blocks, size, litematic_file)
    
    return schem_file, litematic_file

# ---- Main ----
def generate_schematic_from_url(username, img_url, size=64, output_dir="schematics"):
    """Generate a schematic from an image URL with proper error handling"""
    import os
    
    print(f"Generating schematic for {username}...")
    print(f"Using {len(ULTIMATE_PALETTE)} different Minecraft blocks!")
    print(f"Size: {size}x{size}")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # Download and process image
        print(f"Downloading image from URL...")
        response = requests.get(img_url, timeout=10)
        response.raise_for_status()
        
        # Check if content is actually an image
        content_type = response.headers.get('content-type', '')
        if not content_type.startswith('image/'):
            print(f"Error: URL returned {content_type}, not an image")
            return None
            
        img = Image.open(BytesIO(response.content))
        print(f"Successfully loaded image: {img.size[0]}x{img.size[1]}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error downloading image: {e}")
        return None
    except Exception as e:
        print(f"Error processing image: {e}")
        return None
    
    # Convert to blocks + export
    blocks, w, h, l = image_to_blocks(img, size=size)
    
    # Generate filename
    filename = os.path.join(output_dir, f"{username}_pixel_art.litematic")
    export_litematic(blocks, (w, h, l), filename)
    
    print(f"Schematic generation complete!")
    print(f"File saved: {filename}")
    print(f"Use Litematica to import {username}_pixel_art.litematic")
    
    return filename

def generate_schematic_from_file(username, img_path, size=64, output_dir="schematics"):
    """Generate a schematic from a local image file"""
    import os
    
    print(f"Generating schematic for {username}...")
    print(f"Using {len(ULTIMATE_PALETTE)} different Minecraft blocks!")
    print(f"Size: {size}x{size}")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        # Load local image
        print(f"Loading image from: {img_path}")
        if img_path.startswith('http'):
            response = requests.get(img_path, timeout=10)
            response.raise_for_status()
            img = Image.open(BytesIO(response.content))
        else:
            img = Image.open(img_path)
        print(f"Successfully loaded image: {img.size[0]}x{img.size[1]}")
        
    except Exception as e:
        print(f"Error loading image: {e}")
        return None
    
    # Convert to blocks + export both formats
    blocks, w, h, l = image_to_blocks(img, size=size)
    
    # Generate both formats
    base_filename = os.path.join(output_dir, f"{username}_pixel_art")
    schem_file, litematic_file = export_both_formats(blocks, (w, h, l), base_filename)
    
    print(f"Schematic generation complete!")
    print(f"WorldEdit file: {schem_file}")
    print(f"Litematica file: {litematic_file}")
    print(f"Use WorldEdit: //schem load {username}_pixel_art")
    print(f"Use Litematica: Import {username}_pixel_art.litematic")
    
    return schem_file, litematic_file

def create_test_image(size=32):
    """Create a simple test image for testing"""
    import os
    from PIL import Image, ImageDraw
    
    # Create a simple gradient test image
    img = Image.new('RGB', (size, size))
    draw = ImageDraw.Draw(img)
    
    # Create a simple pattern
    for x in range(size):
        for y in range(size):
            # Create a gradient pattern
            r = int((x / size) * 255)
            g = int((y / size) * 255)
            b = 128
            draw.point((x, y), (r, g, b))
    
    # Save test image
    os.makedirs("test_images", exist_ok=True)
    test_path = "test_images/test_gradient.png"
    img.save(test_path)
    print(f"Created test image: {test_path}")
    return test_path

if __name__ == "__main__":
    print("Minecraft Schematic Generator")
    print("Generating GZIP-compressed .schem and .litematic files to schematics/ folder")
    print("=" * 60)
    
    # Create a test image and generate schematics
    size = 128
    print(f"Creating test image ({size}x{size})...")
    image_path = "https://cdn.discordapp.com/attachments/780616063620349982/1409702985302282270/ReidJackV2.png?ex=68b83af6&is=68b6e976&hm=fbd97458c5f10f6c217f8276f133b8f856164746d1bb6c2567908802c40192ae&"
    
    # Generate both .schem (GZIP compressed) and .litematic files
    print(f"\nGenerating schematics...")
    schem_file, litematic_file = generate_schematic_from_file("test_user", image_path, size=size, output_dir="schematics")
    
    print(f"\n[SUCCESS] Generation complete!")
    print(f"Files saved to schematics/ folder:")
    print(f"   - {schem_file} (GZIP compressed for WorldEdit)")
    print(f"   - {litematic_file} (for Litematica mod)")
    print(f"\nUsage:")
    print(f"   WorldEdit: //schem load test_user_pixel_art")
    print(f"   Litematica: Import test_user_pixel_art.litematic")

import rasterio
import numpy as np
import matplotlib.pyplot as plt

with rasterio.open("lahore_thermal.tif") as src:
    band = src.read(1).astype(float)
    nodata = src.nodata
    bounds = src.bounds
    
    # Replace nodata with NaN so it shows as white/transparent
    band[band == nodata] = np.nan
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # LEFT: The actual temperature map
    im = axes[0].imshow(
        band,
        cmap="hot",  # Hot colors = hot temperatures
        extent=[bounds.left, bounds.right, bounds.bottom, bounds.top]
    )
    axes[0].set_title("Thermal Raster Map (Temperature)")
    axes[0].set_xlabel("Longitude (°E)")
    axes[0].set_ylabel("Latitude (°N)")
    axes[0].grid(alpha=0.3)
    cbar = plt.colorbar(im, ax=axes[0], label="Temperature (°C)")
    
    # RIGHT: Histogram of temperature values
    valid = band[~np.isnan(band)]
    axes[1].hist(valid.flatten(), bins=30, color="coral", edgecolor="black")
    axes[1].set_title("Temperature Distribution")
    axes[1].set_xlabel("Temperature (°C)")
    axes[1].set_ylabel("Number of Pixels")
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.savefig("lahore_thermal_viz.png", dpi=1500, bbox_inches="tight")
    plt.show()
    
    print("✅ Visualization saved as lahore_thermal_viz.png")



# import rasterio
# import numpy as np

# print("=" * 70)
# print("READING THE GeoTIFF FILE")
# print("=" * 70)

# # Open the file
# with rasterio.open("lahore_thermal.tif") as src:
    
#     print("\n1️⃣ WHAT IS THIS FILE?")
#     print(f"   Driver: {src.driver}")
#     print(f"   → This is a GeoTIFF (geographical TIFF image)\n")
    
#     print("2️⃣ HOW BIG IS IT?")
#     print(f"   Width (columns): {src.width} pixels")
#     print(f"   Height (rows): {src.height} pixels")
#     print(f"   → Imagine a grid with {src.height} rows and {src.width} columns")
#     print(f"   → Each cell in the grid holds ONE temperature value\n")
    
#     print("3️⃣ HOW MANY BANDS?")
#     print(f"   Number of bands: {src.count}")
#     print(f"   → 1 band = just TEMPERATURE data")
#     print(f"   → If this was satellite RGB photo, it would have 3 bands (Red, Green, Blue)")
#     print(f"   → If this was multispectral, it could have 11+ bands\n")
    
#     print("4️⃣ WHERE IS THIS DATA ON EARTH?")
#     print(f"   CRS (Coordinate Reference System): {src.crs}")
#     print(f"   → EPSG:4326 = WGS84 = regular latitude/longitude")
#     print(f"   → (Not some weird projected coordinate like UTM)\n")
    
#     bounds = src.bounds
#     print(f"   Bounds (geographic extent):")
#     print(f"     Left (west):   {bounds.left:.4f}°")
#     print(f"     Bottom (south): {bounds.bottom:.4f}°")
#     print(f"     Right (east):  {bounds.right:.4f}°")
#     print(f"     Top (north):   {bounds.top:.4f}°")
#     print(f"   → This covers an area in Lahore\n")
    
#     print("5️⃣ WHAT IS THE TRANSFORM?")
#     print(f"   Transform: {src.transform}")
#     print(f"   What it means:")
#     print(f"     • Pixel (0, 0) [top-left] = lon {src.transform.c:.4f}°, lat {src.transform.f:.4f}°")
#     print(f"     • Each pixel = {src.transform.a:.6f}° wide, {src.transform.e:.6f}° tall")
#     print(f"   → TRANSFORM IS THE MAGIC MAP that converts:")
#     print(f"      'I am pixel (row 10, col 20)' ↔ 'I am at lat 31.5°, lon 74.2°'\n")
    
#     print("6️⃣ WHAT IS NODATA?")
#     print(f"   Nodata value: {src.nodata}")
#     print(f"   → -9999 means 'no measurement at this pixel'")
#     print(f"   → Could be a cloud, sensor gap, or masked water\n")
    
#     # NOW READ THE ACTUAL DATA
#     print("=" * 70)
#     print("READING THE ACTUAL PIXEL VALUES")
#     print("=" * 70)
    
#     band = src.read(1)  # Read band 1 (the temperature data)
    
#     print(f"\nBand shape: {band.shape}")
#     print(f"Data type: {band.dtype}")
#     print(f"\nFirst 5×5 pixels of the raster:")
#     print(band[0:5, 0:5])
#     print(f"\n(Notice the -9999 values? Those are nodata pixels)\n")
    
#     print("7️⃣ STATISTICS WITHOUT MASKING NODATA (WRONG!)")
#     print(f"   Min value: {band.min():.2f}")
#     print(f"   Max value: {band.max():.2f}")
#     print(f"   Mean value: {band.mean():.2f}")
#     print(f"   → WRONG! Because -9999 is skewing the statistics\n")
    
#     print("8️⃣ STATISTICS WITH NODATA MASKED (CORRECT!)")
#     valid = band[band != -9999]  # Only keep pixels that are not nodata
#     print(f"   Valid pixels: {len(valid)} out of {band.size}")
#     print(f"   Coverage: {len(valid)/band.size*100:.1f}%")
#     print(f"   Min temp (valid only): {valid.min():.2f}°C")
#     print(f"   Max temp (valid only): {valid.max():.2f}°C")
#     print(f"   Mean temp (valid only): {valid.mean():.2f}°C")
#     print(f"   → CORRECT! Now the stats make sense\n")



# # import numpy as np
# # import rasterio
# # from rasterio.transform import from_bounds

# # # ===================================
# # # CREATE SYNTHETIC THERMAL RASTER
# # # ===================================

# # print("Creating your first GeoTIFF file...\n")

# # # Step 1: Create fake temperature data
# # # Imagine we're mapping temperature across Lahore
# # rows, cols = 50, 50
# # temperature_data = np.random.uniform(25, 42, size=(rows, cols)).astype(np.float32)

# # # Step 2: Add some "missing data" (clouds, sensor gaps)
# # # Real satellites have these
# # temperature_data[5:10, 5:10] = -9999   # This means "no measurement here"
# # temperature_data[40:45, 20:25] = -9999

# # print(f"Temperature grid created: {rows} rows × {cols} columns")
# # print(f"Temperature range (before adding nodata): 25°C to 42°C")
# # print(f"Added nodata pixels at [5:10, 5:10] and [40:45, 20:25]\n")

# # # Step 3: Define WHERE this data is on Earth (Lahore area)
# # # These are REAL latitude/longitude coordinates
# # west = 74.0     # longitude (west edge)
# # east = 74.6     # longitude (east edge)
# # south = 31.2    # latitude (south edge)
# # north = 31.8    # latitude (north edge)

# # print(f"Geographic location: Lahore area")
# # print(f"  Longitude range: {west}° to {east}°")
# # print(f"  Latitude range: {south}° to {north}°")
# # print(f"  (Each pixel = {(east-west)/cols:.4f}° × {(north-south)/rows:.4f}°)\n")

# # # Step 4: Create the TRANSFORM
# # # This tells GDAL: "pixel (0,0) is at longitude {west}, latitude {north}"
# # transform = from_bounds(
# #     west=west,
# #     south=south,
# #     east=east,
# #     north=north,
# #     width=cols,
# #     height=rows
# # )

# # print(f"Transform matrix created:")
# # print(f"  {transform}\n")

# # # Step 5: WRITE to GeoTIFF file
# # output_file = "lahore_thermal.tif"

# # with rasterio.open(
# #     output_file,
# #     mode="w",
# #     driver="GTiff",
# #     height=rows,
# #     width=cols,
# #     count=1,  # 1 band (just temperature, not RGB)
# #     dtype=np.float32,
# #     crs="EPSG:4326",  # WGS84 latitude/longitude
# #     transform=transform,
# #     nodata=-9999  # Mark this as "no data" value
# # ) as dst:
# #     dst.write(temperature_data, 1)  # Write to band 1

# # print(f"✅ GeoTIFF file created: {output_file}")
# # print(f"   File size: {rows}×{cols} pixels")
# # print(f"   Data type: Float32 (allows decimals like 25.3°C)")
# # print(f"   Nodata value: -9999 (marks missing measurements)")





# # # import rasterio
# # # import numpy as np
# # # import matplotlib.pyplot as plt

# # # with rasterio.open("thermal.tif") as src:
# # #     band = src.read(1).astype(float)
# # #     nodata = src.nodata
# # #     bounds = src.bounds

# # # # Replace nodata with NaN for proper display
# # # if nodata is not None:
# # #     band[band == nodata] = np.nan

# # # fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# # # # Plot 1: Raw raster
# # # im = axes[0].imshow(
# # #     band,
# # #     cmap="hot",
# # #     extent=[bounds.left, bounds.right, bounds.bottom, bounds.top]
# # # )
# # # axes[0].set_title("Thermal Raster (Band 1)")
# # # axes[0].set_xlabel("Longitude")
# # # axes[0].set_ylabel("Latitude")
# # # plt.colorbar(im, ax=axes[0], label="Temperature / Value")

# # # # Plot 2: Histogram of valid values
# # # valid = band[~np.isnan(band)]
# # # axes[1].hist(valid.flatten(), bins=50, color="coral", edgecolor="black")
# # # axes[1].set_title("Value Distribution (valid pixels only)")
# # # axes[1].set_xlabel("Pixel Value")
# # # axes[1].set_ylabel("Frequency")

# # # plt.tight_layout()
# # # plt.savefig("raster_overview.png", dpi=150, bbox_inches="tight")
# # # plt.show()

# # # print(f"\nMin (valid): {np.nanmin(band):.2f}")
# # # print(f"Max (valid): {np.nanmax(band):.2f}")
# # # print(f"Mean (valid): {np.nanmean(band):.2f}")


# # # # import rasterio
# # # # import numpy as np

# # # # with rasterio.open("thermal.tif") as src:
# # # #     band = src.read(1)
# # # #     nodata = src.nodata

# # # # print("Without masking:")
# # # # print("  Min:", band.min())
# # # # print("  Max:", band.max())
# # # # print("  Mean:", band.mean())

# # # # # Mask nodata pixels
# # # # if nodata is not None:
# # # #     valid = band[band != nodata]
# # # # else:
# # # #     valid = band.flatten()

# # # # print("\nWith nodata masked:")
# # # # print("  Min:", valid.min())
# # # # print("  Max:", valid.max())
# # # # print("  Mean:", valid.mean().round(2))
# # # # print("  Valid pixels:", len(valid))
# # # # print("  Total pixels:", band.size)
# # # # print("  Coverage:", f"{len(valid)/band.size*100:.1f}%")


# # # # import rasterio
# # # # import numpy as np

# # # # with rasterio.open("thermal.tif") as src:
    
# # # #     print("=== METADATA ===")
# # # #     print("Driver:", src.driver)
# # # #     print("Width:", src.width, "Height:", src.height)
# # # #     print("Number of bands:", src.count)
# # # #     print("CRS:", src.crs)
# # # #     print("Transform:", src.transform)
# # # #     print("Nodata value:", src.nodata)
# # # #     print("Bounds:", src.bounds)
    
# # # #     # Read band 1
# # # #     band = src.read(1)
    
# # # #     print("\n=== BAND DATA ===")
# # # #     print("Shape:", band.shape)
# # # #     print("Dtype:", band.dtype)
# # # #     print("Raw min:", band.min())
# # # #     print("Raw max:", band.max())
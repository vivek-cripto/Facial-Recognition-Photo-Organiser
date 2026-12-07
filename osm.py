from pyrosm import OSM

# Path to your PBF file
pbf_file = r"C:\Users\vivek\Downloads\central-zone-260716.osm.pbf"

# Load the map
osm = OSM(pbf_file)

# Get driving roads
roads = osm.get_network(network_type="driving")

print(roads.head())
print("\nColumns:")
print(roads.columns)
print(f"\nTotal roads: {len(roads)}")
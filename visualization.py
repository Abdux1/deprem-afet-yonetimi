# يحتوي على الوظائف المتعلقة بالرسم والتحليل البصري.
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from shapely.geometry import Point
import geopandas as gpd
from folium import Map, CircleMarker, GeoJson
import pandas as pd

# Turuncudan Kırmızıya özel bir renk haritası tanımla.
cmap = LinearSegmentedColormap.from_list("OrangeRed", ["#F2D43D", "#F20530"])

def plot_earthquake_density(data, turkey_admin):
    """Visualize earthquake density on a map with administrative boundaries."""
    try:
        # Deprem verilerinden GeoDataFrame oluştur.
        geometry = [Point(xy) for xy in zip(data["longitude"], data["latitude"])]
        geo_df = gpd.GeoDataFrame(data, geometry=geometry)

        #GeoPandas ile 'color' ve 'values' arasındaki çakışmayı önlemek için scatter kullanarak çizim yap.

        fig, ax = plt.subplots(figsize=(20, 15))
        
# Arka plan rengini şeffaflıkla ayarla (RGBA formatında).
        ax.set_facecolor('#F4F4F4')  # Daha iyi kontrast için açık gri arka plan.
        ax.patch.set_alpha(0.5)  # Şeffaflığı ayarla (0.5, %50 opaklık için, gerektiğinde ayarla).
        
        # İdari sınırları çiz.
        turkey_admin.boundary.plot(ax=ax, linewidth=1, color="black")
        
        # Hata almamak için noktaları çizmek üzere scatter kullan.
        sc = ax.scatter(
            geo_df.geometry.x, geo_df.geometry.y, 
            s=geo_df["magnitude"] * 5,  # Noktaların boyutunu büyüklüğe göre ayarla.
            c=geo_df["magnitude"],  # Renklendirmeyi büyüklüğe göre yap.
            cmap=cmap, alpha=1,  # Özel renk haritasını kullan (Turuncudan Kırmızıya).
            vmin=4.5, vmax=7.5  # Açık renkleri önlemek için minimum ve maksimum değerleri ayarla. 
        )
        
        # Büyüklük ölçeğini göstermek için renk çubuğu ekle.
        fig.colorbar(sc, ax=ax, label="Magnitude")
        
        plt.title("Türkiye'de Deprem Yoğunluğu Haritası (2010-2024)", fontsize=16)
        plt.xlabel("Longitude", fontsize=14)
        plt.ylabel("Latitude", fontsize=14)
        plt.grid(True)
        plt.show()
    except Exception as e:
        print(f"An error occurred in plot_earthquake_density: {e}")

def generate_interactive_map(data, turkey_admin):
    """Create an interactive map with earthquake locations and administrative boundaries."""
    try:
        # Esri karoları: OSM sunucuları file:// ile açılan sayfaları (Referer yok) 403 ile engeller.
        earthquake_map = Map(
            location=[39.0, 35.0],
            zoom_start=6,
            tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
            attr="Tiles &copy; Esri",
        )

        # Haritaya idari sınırları ekle
        GeoJson(
            turkey_admin,
            name="Provinces",
            style_function=lambda x: {
                "fillColor": "#add8e6",
                "color": "black",
                "weight": 1,
                "fillOpacity": 0.3,
            },
        ).add_to(earthquake_map)

    #    Daha verimli bir yöntemle (apply fonksiyonu) haritaya deprem verilerini ekle
        data.apply(lambda row: CircleMarker(
            location=[row["latitude"], row["longitude"]],
            radius=row["magnitude"] * 1.5,
            popup=(
                f"Location: {row['place']}\n"
                f"Magnitude: {row['magnitude']}\n"
                f"Time: {pd.to_datetime(row['time'], unit='ms')}"
            ),
            color=get_color(row["magnitude"]),  #Büyüklüğe göre renklendir
            fill=True,
            fill_opacity=0.7
        ).add_to(earthquake_map), axis=1)

        return earthquake_map
    except Exception as e:
        print(f"An error occurred in generate_interactive_map: {e}")

def get_color(magnitude):
    """Return color based on earthquake magnitude."""
    if magnitude > 7:
        return "#FF0000"  # Çok şiddetli depremler için kırmızı
    elif magnitude > 5.5:
        return "#FF7F00"  #Şiddetli depremler için turuncu 
    else:
        return "#FFFF00"  # Orta şiddetli depremler için sarı 

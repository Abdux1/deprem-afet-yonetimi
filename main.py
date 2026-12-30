# الملف الرئيسي لتنفيذ البرنامج.
from fetch_data import fetch_earthquake_data, clean_earthquake_data
from geo_utils import download_and_validate_turkey_admin_data, load_turkey_admin_data
from visualization import plot_earthquake_density, generate_interactive_map
import os
import datetime

def save_cleaned_data(data, filename="cleaned_earthquake_data_turkey.csv"):
    """Save cleaned earthquake data to a CSV file with error handling."""
    try:
        data.to_csv(filename, index=False)
        print(f"Cleaned data saved successfully to {filename}")
    except Exception as e:
        print(f"Error saving cleaned data to {filename}: {e}")

def save_interactive_map(map_object, filename="earthquake_map_turkey_provinces_2010_2024.html"):
    """Save the interactive map to an HTML file with error handling."""
    try:
        map_object.save(filename)
        print(f"Interactive map saved successfully to {filename}")
    except Exception as e:
        print(f"Error saving the interactive map to {filename}: {e}")

if __name__ == "__main__":
    # Parametreler
    start_date = "2010-01-01"
    end_date = "2024-12-31"
    min_magnitude = 4.5

    try:
        #  Veriyi Getir ve Temizle
        print("Fetching earthquake data...")
        raw_data = fetch_earthquake_data(start_date, end_date, min_magnitude)
        if not raw_data:
            raise ValueError("No earthquake data fetched. Please check your parameters.")
        
        print("Cleaning earthquake data...")
        cleaned_data = clean_earthquake_data(raw_data)
        
        #  Temizlenmiş Veriyi CSV Dosyasına Kaydet
        save_cleaned_data(cleaned_data)

        # Türkiye idari verilerini indir ve yükle
        print("Downloading and validating Turkey administrative data...")
        download_and_validate_turkey_admin_data()
        turkey_admin = load_turkey_admin_data("tr.json")

        # Veriyi Görselleştir
        print("Visualizing earthquake density on map...")
        plot_earthquake_density(cleaned_data, turkey_admin)

        # İnteraktif Harita Oluştur
        print("Generating interactive map...")
        interactive_map = generate_interactive_map(cleaned_data, turkey_admin)
        
        # Tarih aralığına göre dinamik bir dosya adıyla etkileşimli haritayı kaydet
        map_filename = f"earthquake_map_turkey_provinces_{start_date[:4]}_{end_date[:4]}.html"
        save_interactive_map(interactive_map, map_filename)
    
    except Exception as e:
        print(f"An error occurred: {e}")

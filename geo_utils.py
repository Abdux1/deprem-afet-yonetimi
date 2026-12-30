# يحتوي على الوظائف المتعلقة بتحميل وتحليل البيانات الجغرافية.
import os
import requests
import json
import geopandas as gpd
import time

def download_and_validate_turkey_admin_data():
    url = "https://raw.githubusercontent.com/ozdemirburak/turkey-geojson/master/geojson/turkey.geojson"
    file_path = "tr.json"

    # Dosya Yoksa İndir
    if not os.path.exists(file_path):
        print("Downloading Turkey administrative boundaries data...")
        retries = 3
        for attempt in range(retries):
            try:
                response = requests.get(url)
                if response.status_code == 200:
                    with open(file_path, "wb") as file:
                        file.write(response.content)
                    print("Download successful.")
                    break
                else:
                    raise ValueError(f"Failed to download data. HTTP Status Code: {response.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"Attempt {attempt + 1} failed: {e}")
                if attempt < retries - 1:
                    print("Retrying...")
                    time.sleep(3)  # Tekrar Denemeden Önce Bekleyin
                else:
                    raise ValueError("Failed to download data after multiple attempts.")
    else:
        print("File already exists, skipping download.")

    # JSON Dosyasını Doğrulayın
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            print("Downloaded file content preview:")
            print(content[:500])  # İlk 500 Karakteri Önizleyin
            json_data = json.loads(content)
            if not isinstance(json_data, (dict, list)):
                raise ValueError("Invalid JSON structure.")
        print("Turkey administrative boundaries data is valid.")
    except json.JSONDecodeError:
        os.remove(file_path)
        raise ValueError("Downloaded file is not a valid JSON. Please check the source URL.")

def load_turkey_admin_data(file_path):
    """Load Turkey administrative boundaries data using GeoPandas or fallback to JSON."""
    try:
        print("Loading data using GeoPandas...")
        return gpd.read_file(file_path)
    except Exception as e:
        print(f"GeoPandas failed to load the file. Falling back to JSON. Error: {e}")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            print("Successfully loaded data using JSON.")
            return gpd.GeoDataFrame.from_features(data["features"])
        except Exception as e:
            print(f"Failed to load the data using JSON. Error: {e}")
            raise

# Örnek Kullanım
if __name__ == "__main__":
    download_and_validate_turkey_admin_data()
    turkey_admin_data = load_turkey_admin_data("tr.json")
    print(turkey_admin_data.head())  # Verinin İlk Birkaç Satırını Önizleyin


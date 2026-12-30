# يحتوي على الوظائف المتعلقة بجلب البيانات من API ومعالجتها.
import requests
import pandas as pd
from datetime import datetime

def fetch_earthquake_data(start_date, end_date, min_magnitude):
    """Fetch earthquake data from USGS API."""
    url = "https://earthquake.usgs.gov/fdsnws/event/1/query"
    params = {
        "format": "geojson",
        "starttime": start_date,
        "endtime": end_date,
        "minmagnitude": min_magnitude,
        "minlatitude": 35.0,
        "maxlatitude": 42.1,
        "minlongitude": 25.7,
        "maxlongitude": 44.8
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Yanıt kodu başarısız olduysa `HTTPError` yükseltir.
        data = response.json()
        return data.get('features', [])
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch data from USGS API: {e}")
    except KeyError:
        raise Exception("Unexpected response format from USGS API")

def clean_earthquake_data(data):
    """Clean earthquake data and prepare for analysis."""
    records = []
    for feature in data:
        properties = feature.get('properties', {})
        geometry = feature.get('geometry', {})
        if geometry and properties:
            try:
                records.append({
                    "time": datetime.utcfromtimestamp(properties.get("time") / 1000) if properties.get("time") else None,
                    "place": properties.get("place"),
                    "magnitude": properties.get("mag"),
                    "latitude": geometry['coordinates'][1],
                    "longitude": geometry['coordinates'][0]
                })
            except KeyError as e:
                print(f"Missing key in feature data: {e}")
                continue  # Eksik veya bozuksa bu özelliği atla.

    # DataFrame'e dönüştür.
    df = pd.DataFrame(records)
    
# Eksik değerler varsa işle (örneğin, büyüklük veya konum bilgisi eksik olan satırları sil).
    df = df.dropna(subset=["magnitude", "place", "latitude", "longitude"])
    
# İsteğe bağlı olarak, gerekirse 'time' sütununu okunabilir bir tarih formatına dönüştür.
    df["time"] = pd.to_datetime(df["time"])
    
    return df

# Örnek kullanım:
if __name__ == "__main__":
    start_date = "2022-01-01"
    end_date = "2022-12-31"
    min_magnitude = 4.5

    try:
        data = fetch_earthquake_data(start_date, end_date, min_magnitude)
        if data:
            earthquake_df = clean_earthquake_data(data)
            print(earthquake_df.head())
        else:
            print("No earthquake data found for the given parameters.")
    except Exception as e:
        print(f"Error: {e}")

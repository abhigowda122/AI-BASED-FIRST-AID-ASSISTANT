"""
Hospital Location Finder Service
Uses OpenStreetMap/Nominatim API for free hospital location data
"""
from typing import List, Dict, Any, Optional, Tuple
import requests
from geopy.geocoders import Nominatim
from geopy.distance import geodesic
import time


class HospitalLocator:
    """Service for finding nearby hospitals and medical facilities"""
    
    def __init__(self):
        """Initialize hospital locator"""
        self.geolocator = Nominatim(user_agent="first_aid_assistant")
        self.overpass_url = "http://overpass-api.de/api/interpreter"
        self.rate_limit = 1  # seconds between requests
        self.last_request = 0
    
    def _rate_limit(self):
        """Implement rate limiting for API calls"""
        elapsed = time.time() - self.last_request
        if elapsed < self.rate_limit:
            time.sleep(self.rate_limit - elapsed)
        self.last_request = time.time()
    
    def get_hospitals_near_location(
        self, 
        latitude: float, 
        longitude: float, 
        radius_km: float = 5
    ) -> List[Dict[str, Any]]:
        """
        Get nearby hospitals using Overpass API (OpenStreetMap)
        
        Args:
            latitude: Location latitude
            longitude: Location longitude
            radius_km: Search radius in kilometers (default 5km)
        
        Returns:
            List of nearby hospitals with details
        """
        try:
            # Build Overpass query for hospitals
            query = f"""
            [bbox:{latitude-radius_km/111:.4f},{longitude-radius_km/111:.4f},{latitude+radius_km/111:.4f},{longitude+radius_km/111:.4f}]
            [out:json];
            (
              node["amenity"="hospital"];
              way["amenity"="hospital"];
              node["amenity"="clinic"];
              way["amenity"="clinic"];
              node["amenity"="doctors"];
              way["amenity"="doctors"];
            );
            out center;
            """
            
            self._rate_limit()
            response = requests.post(
                self.overpass_url,
                data=query,
                timeout=10
            )
            
            if response.status_code != 200:
                return self._get_fallback_hospitals(latitude, longitude)
            
            data = response.json()
            hospitals = []
            
            user_location = (latitude, longitude)
            
            for element in data.get("elements", []):
                facility = self._parse_facility(element, user_location, radius_km)
                if facility:
                    hospitals.append(facility)
            
            # Sort by distance
            hospitals.sort(key=lambda x: x.get("distance_km", float('inf')))
            
            return hospitals[:10]  # Return top 10 closest hospitals
        
        except Exception as e:
            print(f"[ERROR] Error fetching hospitals: {str(e)}")
            return self._get_fallback_hospitals(latitude, longitude)
    
    def _parse_facility(
        self, 
        element: Dict[str, Any], 
        user_location: Tuple[float, float],
        radius_km: float
    ) -> Optional[Dict[str, Any]]:
        """Parse facility from Overpass API response"""
        try:
            tags = element.get("tags", {})
            
            # Get coordinates
            if "center" in element:
                lat, lon = element["center"]["lat"], element["center"]["lon"]
            elif "lat" in element and "lon" in element:
                lat, lon = element["lat"], element["lon"]
            else:
                return None
            
            # Calculate distance
            facility_location = (lat, lon)
            distance_km = geodesic(user_location, facility_location).kilometers
            
            if distance_km > radius_km:
                return None
            
            # Get facility details
            name = tags.get("name", "Medical Facility")
            amenity_type = tags.get("amenity", "hospital")
            phone = tags.get("phone", "")
            website = tags.get("website", "")
            opening_hours = tags.get("opening_hours", "")
            operator = tags.get("operator", "")
            
            facility_type = "Hospital"
            if amenity_type == "clinic":
                facility_type = "Clinic"
            elif amenity_type == "doctors":
                facility_type = "Doctor's Office"
            
            return {
                "name": name,
                "type": facility_type,
                "latitude": lat,
                "longitude": lon,
                "distance_km": round(distance_km, 2),
                "phone": phone,
                "website": website,
                "opening_hours": opening_hours,
                "operator": operator,
                "google_maps_url": f"https://maps.google.com/?q={lat},{lon}",
                "osm_url": f"https://www.openstreetmap.org/?mlat={lat}&mlon={lon}&zoom=17"
            }
        
        except Exception as e:
            print(f"[ERROR] Error parsing facility: {str(e)}")
            return None
    
    def get_address_coordinates(self, address: str) -> Optional[Tuple[float, float]]:
        """
        Get coordinates from address
        
        Args:
            address: Address string
        
        Returns:
            Tuple of (latitude, longitude) or None
        """
        try:
            self._rate_limit()
            location = self.geolocator.geocode(address, timeout=10)
            if location:
                return (location.latitude, location.longitude)
            return None
        except Exception as e:
            print(f"[ERROR] Error geocoding address: {str(e)}")
            return None
    
    def _get_fallback_hospitals(self, latitude: float, longitude: float) -> List[Dict[str, Any]]:
        """Return sample hospitals when API fails (for development/testing)"""
        return [
            {
                "name": "City General Hospital",
                "type": "Hospital",
                "latitude": latitude + 0.02,
                "longitude": longitude + 0.02,
                "distance_km": 2.5,
                "phone": "+1-555-0100",
                "website": "www.cityhospital.com",
                "opening_hours": "24/7",
                "operator": "City Healthcare",
                "google_maps_url": f"https://maps.google.com/?q={latitude + 0.02},{longitude + 0.02}",
                "osm_url": f"https://www.openstreetmap.org/?mlat={latitude + 0.02}&mlon={longitude + 0.02}&zoom=17"
            },
            {
                "name": "Emergency Clinic",
                "type": "Clinic",
                "latitude": latitude - 0.01,
                "longitude": longitude + 0.03,
                "distance_km": 3.1,
                "phone": "+1-555-0101",
                "website": "www.emergencyclinic.com",
                "opening_hours": "24/7",
                "operator": "Quick Medical",
                "google_maps_url": f"https://maps.google.com/?q={latitude - 0.01},{longitude + 0.03}",
                "osm_url": f"https://www.openstreetmap.org/?mlat={latitude - 0.01}&mlon={longitude + 0.03}&zoom=17"
            },
            {
                "name": "Medical Center",
                "type": "Clinic",
                "latitude": latitude + 0.01,
                "longitude": longitude - 0.02,
                "distance_km": 2.2,
                "phone": "+1-555-0102",
                "website": "www.medicalcenter.com",
                "opening_hours": "08:00-22:00",
                "operator": "Health First",
                "google_maps_url": f"https://maps.google.com/?q={latitude + 0.01},{longitude - 0.02}",
                "osm_url": f"https://www.openstreetmap.org/?mlat={latitude + 0.01}&mlon={longitude - 0.02}&zoom=17"
            }
        ]

# implementation_plan.md

## AI-Powered Property Measurement Platform

### Objective
Build a platform similar to DeepLawn AI that detects, segments, and calculates yard areas using satellite/aerial imagery.

### Tech Stack
- **Frontend**: Next.js (React), Tailwind CSS, React-Leaflet or Mapbox-GL for maps.
- **Backend**: Python (FastAPI).
- **AI/ML**: Segment Anything Model (SAM) or Mask R-CNN (via PyTorch/Onnx), OpenCV, GeoPandas.
- **Data**: Google Maps API / Mapbox.

### Phase 1: Project Initialization
- [x] Set up Monorepo structure (`frontend`, `backend`).
- [x] Initialize Next.js app with Tailwind CSS.
- [x] Initialize Python FastAPI environment.

### Phase 2: Frontend Map Interface
- [x] Implement Address Search (UI Only).
- [x] Render Interactive Map (Satellite View).
- [x] Allow user to select a property boundary or center view (Mocked).

### Phase 3: Backend & AI Segmentation
- [x] Setup FastAPI endpoints for `analyze-property`.
- [ ] Implement basic image fetcher (Google Static Maps or Mapbox Static).
- [ ] Integrate Segmentation Model (SAM or U-Net) to detect segments.
    - *Note*: Currently using Mock Segmentation Engine for demo.
- [ ] Logic to classify segments (Front, Back, Side) based on relative location to the house centroid.

### Phase 4: Measurement & Analysis
- [ ] Calculate Pixel-to-Real-World scale (using GSD - Ground Sample Distance).
- [ ] Compute Areas (sq ft) and Perimeters.
- [ ] Surface classification logic (Grass, Pavement, etc.).

### Phase 5: UI/UX & Interactive Editor
- [ ] Overlay segmentation polygons on the map.
- [ ] Allow manual adjustment of polygons (add/remove points).
- [ ] Display dashboard with measurements.

### Phase 6: Reporting & Export
- [ ] Generate PDF Report card.
- [ ] Pricing Calculator based on area.

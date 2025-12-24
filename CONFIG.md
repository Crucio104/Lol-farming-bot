# League of Legends Bot - Configuration Guide

## Mid Lane Specific Setup

This bot has been trained exclusively for mid lane farming. The following coordinates and configurations are optimized for mid lane gameplay:

### Screen Coordinates

The bot uses fixed screen coordinates for interaction. These are set for mid lane positioning:

- Champion center position: (875, 500)
- Attack click position: (506, 728)
- Retreat position: (1061, 359)
- Back position: (422, 769)

## YOLO Model Training

To train your own model:

```bash
from ultralytics import YOLO

model = YOLO("yolov11n.pt")
results = model.train(
    data="path/to/dataset.yaml",
    epochs=100,
    imgsz=640,
    device=0
)
```

## Troubleshooting

### Bot not detecting minions
- Ensure the model file (best.pt) is in the correct location
- Check that object detection confidence threshold is appropriate
- Verify that minion colors match training data

### Bot not clicking correctly
- Adjust screen coordinates based on your resolution
- Ensure League of Legends window is in focus
- Check that pyautogui coordinates match your UI layout

### High latency issues
- Reduce detection frequency by adjusting sleep intervals
- Check GPU availability for YOLO inference
- Monitor system resources during execution

## Performance Optimization

- Use GPU inference: Place YOLO model on CUDA device
- Batch processing: Modify stream prediction for better throughput
- Resolution scaling: Lower input resolution for faster detection

## Limitations

- **Lane Restriction:** Bot is trained only for mid lane farming
- **Champion Interaction:** Minimal combat logic beyond minion farming and tower evasion
- **Map Awareness:** No awareness of jungler or other lanes
- **Wave Management:** No freeze or slow-push mechanics
- **Item Adaptation:** No logic to adapt to item builds or opponents

## Adapting for Other Lanes

To use this bot in other lanes, you would need to:

1. Retrain the model with data from the target lane
2. Adjust screen coordinates for different lane positioning
3. Modify minion priority logic based on lane-specific dynamics
4. Update threat detection for different tower positions

These modifications are beyond the scope of this project as trained.

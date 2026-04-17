# Assignment Patterns

## Pattern A: Labeled Clustering Coursework

Typical signs:

- a known dataset
- fixed class count or fixed `k`
- true labels available
- confusion matrix or accuracy required

Recommended outputs:

- sampled dataset description
- preprocessing notes
- algorithm result labels and centers
- mapped confusion matrix
- accuracy and optional ARI, NMI, FMI
- 2D and 3D clustering figures

## Pattern B: Multi-k Real-World Clustering

Typical signs:

- real domain data
- `k` not fixed in advance
- request for best `k` analysis
- emphasis on metric comparison

Recommended outputs:

- one metrics table across several `k`
- SSE curve or elbow plot
- silhouette, CH, DB comparison
- 3D or 2D view for representative `k` values
- short explanation of why one `k` is more reasonable

## Pattern C: Noise And Ablation Comparison

Typical signs:

- one target algorithm plus one baseline
- same data under noise or perturbation
- request to show robustness advantage

Recommended outputs:

- fixed shared setting for both methods
- one comparison table with all metrics
- convergence figures for both methods
- representative result figures
- explicit analysis of which noise type creates the gap

## Pattern D: Image Segmentation Coursework

Typical signs:

- synthetic or real images
- foreground and background separation
- original image plus segmented result required

Recommended outputs:

- original image
- noisy image if present
- ground truth mask if available
- one output panel per method
- Accuracy, IoU, Dice when labels exist
- short analysis tied to visible foreground and background errors

## Pattern E: Report-Driven Coursework

Typical signs:

- strong formatting requirements
- Word document required
- figures and tables must be embedded

Recommended workflow:

- finish code and outputs first
- lock final metrics and image paths
- draft the report from saved artifacts
- only then do docx layout adjustments
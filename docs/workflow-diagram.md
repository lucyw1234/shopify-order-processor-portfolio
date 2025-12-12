# System Workflow Diagram

```mermaid
graph TD
    A[Shopify Storefront] -->|Customer Checkout| B(Zapier: Trigger)
    B --> C{Filter: Is Paid?}
    C -- No --> D[Stop Workflow]
    C -- Yes --> E[Google Sheets Database]
    
    E -->|New Row Detected| F[Zap 2: Email Logic]
    F --> G[Formatter: Fix Name]
    G --> H[Gmail: Send Receipt]
    
    E -->|New Row Detected| I[Zap 3: VIP Alert]
    I --> J{Value > $100?}
    J -- No --> K[Ignore]
    J -- Yes --> L[Slack: Notify Team]
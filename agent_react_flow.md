```mermaid
flowchart TD
    Start((__start__))
    assistant[assistant]
    tools[tools]
    End((__end__))

    Start --> assistant
    assistant -.-> tools
    tools --> assistant
    assistant -.-> End

    style Start fill:#ffffff,stroke:#9370db,stroke-width:2px,rx:15,ry:15,color:#000000
    style assistant fill:#e6e6fa,stroke:#9370db,stroke-width:2px,rx:8,ry:8,color:#000000
    style tools fill:#ffffff,stroke:#9370db,stroke-width:2px,rx:8,ry:8,color:#000000
    style End fill:#9370db,stroke:#9370db,stroke-width:2px,rx:15,ry:15,color:#000000

    linkStyle 0 stroke:#b0b0b0,stroke-width:2px
    linkStyle 1 stroke:#b0b0b0,stroke-width:2px,stroke-dasharray:3,3
    linkStyle 2 stroke:#b0b0b0,stroke-width:2px
    linkStyle 3 stroke:#b0b0b0,stroke-width:2px,stroke-dasharray:3,3

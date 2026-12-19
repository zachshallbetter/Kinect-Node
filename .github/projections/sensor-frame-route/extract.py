"""Describe the source paths that support the README diagram."""

from projections import result

entities = [
    {
        "id": "sensor",
        "kind": "sensor",
        "label": "Depth sensor",
        "evidence": [
            {
                "kind": "file",
                "source": "src/services/sensors/depth-sensor.js"
            }
        ]
    },
    {
        "id": "kinect",
        "kind": "service",
        "label": "Kinect Service",
        "evidence": [
            {
                "kind": "file",
                "source": "src/services/kinect-service.js"
            }
        ]
    },
    {
        "id": "socket",
        "kind": "transport",
        "label": "WebSocket service",
        "evidence": [
            {
                "kind": "file",
                "source": "src/services/websocket-service.js"
            }
        ]
    },
    {
        "id": "client",
        "kind": "client",
        "label": "Node client",
        "evidence": [
            {
                "kind": "file",
                "source": "src/client/index.js"
            }
        ]
    }
]

relationships = [
    {
        "id": "sensor-kinect",
        "kind": "frame",
        "from": "sensor",
        "to": "kinect"
    },
    {
        "id": "kinect-socket",
        "kind": "broadcasts",
        "from": "kinect",
        "to": "socket"
    },
    {
        "id": "socket-client",
        "kind": "sends",
        "from": "socket",
        "to": "client"
    }
]

result(schema="dag/v0", entities=entities, relationships=relationships)

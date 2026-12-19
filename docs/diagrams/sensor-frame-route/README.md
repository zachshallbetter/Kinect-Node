# How sensor frames reach the client

The sensor emits a frame. Kinect Service hands it to the WebSocket service, and the Node client emits a frame event when it receives the message. This diagram follows the source code.

This diagram uses a source-linked model of the implementation. Update the projection when these source paths change.

- [src/services/sensors/depth-sensor.js](../../../src/services/sensors/depth-sensor.js)
- [src/services/kinect-service.js](../../../src/services/kinect-service.js)
- [src/services/websocket-service.js](../../../src/services/websocket-service.js)
- [src/client/index.js](../../../src/client/index.js)

From the repository root, run [GitHub Next Projections](https://github.com/githubnext/projections) 0.8.0 with an unused output path, then replace the checked-in image.

```sh
projections show -p sensor-frame-route --trust --theme dark --fit --max-width 720 --max-height 480 --png /tmp/sensor-frame-route.png
```

# Kinect Node

**Stream Kinect v2 sensor data over a WebSocket.** A Node.js service streams depth, color, body and infrared data to a browser or another process.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](package.json) [![Package: 2.0.0](https://img.shields.io/badge/package-2.0.0-1bb39c)](package.json)

> This hobby project has unfinished sensor features and does not include the viewer named in the package manifest. See [Status](#status).

## Requirements

- Windows with a Kinect v2 sensor and the Kinect for Windows SDK 2.0. The [`kinect2`](https://www.npmjs.com/package/kinect2) package this service uses talks to that SDK.
- Node.js 16 or later (`engines` in `package.json`).

## Install and run

```bash
git clone https://github.com/zachshallbetter/Kinect-Node.git
cd Kinect-Node
npm install
npm run start:service      # node src/services/kinect-service.js
npm run dev:service        # the same, under nodemon with --inspect
```

Requiring `src/services/kinect-service.js` creates a `KinectService`, opens the device and starts the WebSocket server straight away; the module exports that running instance. The package is not published to npm. `npm run start:viewer`, `dev:viewer` and `dev` point at `src/viewer/main.js` (an Electron app), which does not exist here, so they fail.

## How it works

`KinectService` opens the device, starts a WebSocket server and creates one sensor object per enabled sensor (depth, color, body, infrared). Each sensor processes frames in a worker thread, using a shared buffer pool, and the service broadcasts the results to every identified client. When `frameSync` is enabled, a multi-source reader also broadcasts time-aligned frames across sensors.

| Part | File |
| --- | --- |
| Service and message routing | `src/services/kinect-service.js` |
| Defaults for every setting | `src/services/service-config.js` |
| WebSocket server | `src/services/websocket-service.js` |
| Sensors and their workers | `src/services/sensors/`, `src/services/workers/` |
| Buffer pool, multi-source reader, logging | `src/services/buffer-pool.js`, `multi-source-reader.js`, `logging-service.js` |
| Node client | `src/client/index.js` |
| Tests (Mocha, Chai, Sinon) | `tests/` |

## How sensor frames reach the client

The sensor emits a frame. Kinect Service hands it to the WebSocket service, and the Node client emits a frame event when it receives the message. This diagram follows the source code.

![How sensor frames reach the client. The sensor emits a frame. Kinect Service hands it to the WebSocket service, and the Node client emits a frame event when it receives the message. This diagram follows the source code.](docs/diagrams/sensor-frame-route/overview-dark.png)

[Source and refresh command](docs/diagrams/sensor-frame-route/README.md) · [GitHub Next Projections](https://github.com/githubnext/projections)

## WebSocket protocol

The server listens on port 8008 (the next free port if that is taken), on all network interfaces, with no authentication. Keep it on a trusted network. The `network.websocket.host` and `port` values in the config are used by the client, not by the server.

1. The server sends `{ "type": "identify", "clientId": ... }` when a client connects.
2. The client must reply with `{ "type": "identify", "name", "version", "platform", "capabilities" }` within 5 seconds or it is disconnected. The server answers with `welcome` (`sessionId`, `serverVersion`).
3. After that the client can send `startSensor` and `stopSensor` (with `sensorType`: `depth`, `color`, `body` or `infrared`), `setLED` (`color`) and `setIREmitter` (`enabled`).
4. The server broadcasts `frame` (`sensorType`, `data`), `frameSync` (`frame`), `movement` and `gesture` (body sensor), plus `stats` and `error` messages.

## Client

`src/client/index.js` exports `KinectClient`, which handles identification and reconnecting and emits `connected`, `ready`, `frame`, `stats`, `error` and `disconnected`. It takes the same config shape as the service:

```js
const KinectClient = require('./src/client');
const { defaultConfig } = require('./src/services/service-config');

const client = new KinectClient(defaultConfig);
client.on('ready', ({ sessionId }) => client.startSensor('depth'));
client.on('frame', (sensorType, data) => console.log(sensorType, data));
client.connect();
```

## Configuration

All defaults live in `src/services/service-config.js`: frame sizes, frames per second and worker limits per sensor, depth colorizing and point-cloud options, body smoothing, buffer pool sizes, frame-sync windows and log settings. `config.json` at the repository root repeats the same values but nothing in `src` reads it. Only the infrared sensor is disabled by default. Logs are written under `./logs/service`.

## Testing

```bash
npm test          # runs eslint first (pretest), then Mocha on tests/**/*.test.js
npm run lint
```

## Status

- [TODO.md](TODO.md) lists the open work (infrared processing, gesture recognition, audio and worker pooling among it) and [NOTES.md](NOTES.md) holds the original design notes, which are not user documentation.
- Frame synchronization and worker health handling are listed as needing improvement in NOTES.md.
- `package.json` lists the author as "KinectNode Team" with a placeholder address, so there is no support contact; use the repository's issues.

## License

MIT, as declared in `package.json`. The repository does not contain a LICENSE file.

---
title: 'open-mjpg-streamer: open-mjpg-streamer'
cve: ''
severity: 中危
type: ''
vendor: ''
product: open-mjpg-streamer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/open-mjpg-streamer.yaml
biupoc_url: https://poc.biu.life/ti/rL7juTGBAhy_B3Dmc-iioyhE0bZyX06PexDa-5EWeSrA9zVVAAPByxKdRPgDBXE
references:
- https://github.com/jacksonliam/mjpg-streamer
- https://sourceforge.net/projects/mjpg-streamer/
- https://krystof.io/mjpg-streamer-on-a-raspberry-pi-zero-w-with-a-usb-webcam-streaming-setup/
- https://forums.raspberrypi.com/viewtopic.php?t=48597
- https://blog.miguelgrinberg.com/post/how-to-build-and-run-mjpg-streamer-on-the-raspberry-pi
- https://pypi.org/project/mjpeg-streamer/
- https://www.sigmdel.ca/michel/ha/rpi/streaming_en.html
- https://snapcraft.io/mjpg-streamer
---

# open-mjpg-streamer: open-mjpg-streamer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rL7juTGBAhy_B3Dmc-iioyhE0bZyX06PexDa-5EWeSrA9zVVAAPByxKdRPgDBXE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：open-mjpg-streamer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Open mjpg-streamer service sharing webcam/camera feed

## PoC

```yaml
id: open-mjpg-streamer

info:
  name: open-mjpg-streamer
  author: gboddin
  severity: medium
  description: Open mjpg-streamer service sharing webcam/camera feed
  reference:
    - https://github.com/jacksonliam/mjpg-streamer
  metadata:
    max-request: 1
  tags: iot,webcam,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}/?action=stream"

    max-size: 2048

    matchers-condition: and
    matchers:
      - type: word
        words:
          - 'MJPG-Streamer/0.2'
        part: header

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100e02377eb9ab9cd9259d7a6f3b4d74554170ffb0a861067e79a519d2bfb832cd9022100a17718fc6e11d34f3efd1c48dd00e18f5e314650aba4793d0b587d2b8bc29d3d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_open-mjpg-streamer-open-mjpg-streamer.yaml`](../../pocs/2025/2025_open-mjpg-streamer-open-mjpg-streamer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/open-mjpg-streamer.yaml
- https://github.com/jacksonliam/mjpg-streamer
- https://sourceforge.net/projects/mjpg-streamer/
- https://krystof.io/mjpg-streamer-on-a-raspberry-pi-zero-w-with-a-usb-webcam-streaming-setup/
- https://forums.raspberrypi.com/viewtopic.php?t=48597
- https://blog.miguelgrinberg.com/post/how-to-build-and-run-mjpg-streamer-on-the-raspberry-pi
- https://pypi.org/project/mjpeg-streamer/
- https://www.sigmdel.ca/michel/ha/rpi/streaming_en.html
- https://snapcraft.io/mjpg-streamer

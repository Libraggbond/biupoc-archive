---
title: 'raspberry-shake-config: Raspberry Shake Config Detection'
cve: ''
severity: 中危
type: ''
vendor: ''
product: raspberry shake config
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/raspberry-shake-config.yaml
biupoc_url: https://poc.biu.life/ti/BoKSxz6c7cW9szeBB3OyiDnmM0E4WOaRLsyWKVL_3wvvpab2wV_g86Uogl22SLoIlxybvc4735UM2uKgvhZZS0EZr8I
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/iot/raspberry-shake-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=00dd79cb701644c920a0cb3eb53da02dbc6cd928+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.3
- https://manual.raspberryshake.org/quickstart.html
- https://raspberryshake.org/wp-content/uploads/OGS_RS_QuickStart1.pdf
- https://raspberryshake.org/rsdocs/Quick-start-Guide.pdf
---

# raspberry-shake-config: Raspberry Shake Config Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BoKSxz6c7cW9szeBB3OyiDnmM0E4WOaRLsyWKVL_3wvvpab2wV_g86Uogl22SLoIlxybvc4735UM2uKgvhZZS0EZr8I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：raspberry shake config
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The Shake Board digitizer receives, processes, and interprets the sensor data in real-time, allowing for the Raspberry Pi computer to export the data for easy access. The data output can be displayed and analyzed using our own comprehensive set of web tools or any standard seismological software.

## PoC

```yaml
id: raspberry-shake-config

info:
  name: Raspberry Shake Config Detection
  author: pussycat0x
  severity: medium
  description: |
    The Shake Board digitizer receives, processes, and interprets the sensor data in real-time, allowing for the Raspberry Pi computer to export the data for easy access. The data output can be displayed and analyzed using our own comprehensive set of web tools or any standard seismological software.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"Raspberry Shake Config"
  tags: misconfig,unauth,iot,raspberry,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Raspberry Shake Config"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502202fc76a6f916d7f71068f328d9cf2dcbcd880710ee4d8b6f3a87bccc2acac19bd02210096da484b1f5f4874f501764f6f194138c50645b42f7f1ff76cf45c8459311921:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_raspberry-shake-config-raspberry-shake-config-detection.yaml`](../../pocs/2025/2025_raspberry-shake-config-raspberry-shake-config-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/raspberry-shake-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/iot/raspberry-shake-config.yaml
- https://github.com/projectdiscovery/nuclei-templates/commits?after=00dd79cb701644c920a0cb3eb53da02dbc6cd928+34
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.3.3
- https://manual.raspberryshake.org/quickstart.html
- https://raspberryshake.org/wp-content/uploads/OGS_RS_QuickStart1.pdf
- https://raspberryshake.org/rsdocs/Quick-start-Guide.pdf

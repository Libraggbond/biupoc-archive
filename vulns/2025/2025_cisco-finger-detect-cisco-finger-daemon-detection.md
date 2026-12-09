---
title: 'cisco-finger-detect: Cisco Finger Daemon Detection'
cve: ''
severity: 低危
type: ''
vendor: cisco
product: Cisco Finger Daemon
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/cisco-finger-detect.yaml
biupoc_url: https://poc.biu.life/ti/6-8RYAuBL5E6Pg350-MTa3GEuDGTTUUm0bB-ql66l_QbJU6y_c7HmMjoL98uV3nydwZSf9IEH0peVcD1YXhluBA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/cisco-finger-detect.yaml
- https://s4e.io/tools/cisco-fingerd-detection-scanner
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/bsm/configuration/xe-16-8/bsm-xe-16-8-book/bsm-basic-sys-manage.html
- https://community.cisco.com/t5/networking-knowledge-base/how-to-enable-and-disable-the-finger-service-or-protocol-in/ta-p/3113260
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a9ace7d3b39b117970faee3599e1bee956b71a18+34
---

# cisco-finger-detect: Cisco Finger Daemon Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6-8RYAuBL5E6Pg350-MTa3GEuDGTTUUm0bB-ql66l_QbJU6y_c7HmMjoL98uV3nydwZSf9IEH0peVcD1YXhluBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Cisco Finger Daemon
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The finger daemon runs on TCP port 79. The client will (in the case of remote hosts) open a connection to port 79.

## PoC

```yaml
id: cisco-finger-detect

info:
  name: Cisco Finger Daemon Detection
  author: pussycat0x
  severity: low
  description: |
    The finger daemon runs on TCP port 79. The client will (in the case of remote hosts) open a connection to port 79.
  metadata:
    verified: true
    max-request: 1
    shodan-query: product:"Cisco fingerd"
  tags: network,finger,detect,cisco,detection,tcp,discovery
tcp:
  - inputs:
      - data: "\n"

    host:
      - "{{Hostname}}"
    port: 79

    matchers:
      - type: word
        part: body
        words:
          - "Interface"
          - "Mode"
          - "User"
        condition: and
# digest: 4a0a00473045022019a10e47af7772d33b865e947a28033789baef287426a62907c2fa79c95e63d5022100cc79ab1f793d5ea0739018cd0dfd74f81f59ef273987a6dce335e0fa9a16ac84:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cisco-finger-detect-cisco-finger-daemon-detection.yaml`](../../pocs/2025/2025_cisco-finger-detect-cisco-finger-daemon-detection.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/network/detection/cisco-finger-detect.yaml
- https://s4e.io/tools/cisco-fingerd-detection-scanner
- https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/bsm/configuration/xe-16-8/bsm-xe-16-8-book/bsm-basic-sys-manage.html
- https://community.cisco.com/t5/networking-knowledge-base/how-to-enable-and-disable-the-finger-service-or-protocol-in/ta-p/3113260
- https://github.com/projectdiscovery/nuclei-templates/commits?after=a9ace7d3b39b117970faee3599e1bee956b71a18+34

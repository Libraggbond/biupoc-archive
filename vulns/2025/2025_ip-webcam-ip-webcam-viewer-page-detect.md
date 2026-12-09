---
title: 'ip-webcam: IP Webcam Viewer Page - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ip webcam
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/ip-webcam.yaml
biupoc_url: https://poc.biu.life/ti/ohWPbUBWvyfHk17kDArvs2J7ZbBGc9TJ5AHOVenXHrB-x8FGwnSWG6rnlENtAWzazVP5KynhvmAl6Px5-A
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/ip-webcam.yaml
- https://play.google.com/store/apps/details?id=com.pas.webcam
- https://ipvm.com/discussions/ip-camera-finder--2
- https://www.tp-link.com/us/support/faq/304/
- https://digi.ninja/projects/ip_camera_finder.php
- https://anycam.io/
- https://ip-camera-viewer.en.softonic.com/download
- https://chromewebstore.google.com/detail/myipcam/hehdcdgdfhanbcbdkakahgpfinojokob
---

# ip-webcam: IP Webcam Viewer Page - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ohWPbUBWvyfHk17kDArvs2J7ZbBGc9TJ5AHOVenXHrB-x8FGwnSWG6rnlENtAWzazVP5KynhvmAl6Px5-A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ip webcam
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Searches for exposed webcams by querying the endpoint and the existence of IP Webcam in the body.

## PoC

```yaml
id: ip-webcam

info:
  name: IP Webcam Viewer Page - Detect
  author: gy741
  severity: low
  description: |
    Searches for exposed webcams by querying the  endpoint and the existence of IP Webcam in the body.
  metadata:
    verified: true
    max-request: 1
    shodan-query: http.favicon.hash:-601917817
  tags: webcam,iot,detect,discovery

http:
  - method: GET
    path:
      - "{{BaseURL}}"

    matchers:
      - type: word
        part: body
        words:
          - '<title>IP Webcam</title>'
          - 'Pavel Khlebovich'
        condition: and
# digest: 4b0a00483046022100802c5b842aa22c60b6585379311e3f9fe6b3c111b70a128492adc4921cd8b75d022100ebd78662fcae3800bdd05374ac8161deb530d30c4856ddb69538f8646af9dd55:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ip-webcam-ip-webcam-viewer-page-detect.yaml`](../../pocs/2025/2025_ip-webcam-ip-webcam-viewer-page-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/iot/ip-webcam.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.0.4
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/technologies/ip-webcam.yaml
- https://play.google.com/store/apps/details?id=com.pas.webcam
- https://ipvm.com/discussions/ip-camera-finder--2
- https://www.tp-link.com/us/support/faq/304/
- https://digi.ninja/projects/ip_camera_finder.php
- https://anycam.io/
- https://ip-camera-viewer.en.softonic.com/download
- https://chromewebstore.google.com/detail/myipcam/hehdcdgdfhanbcbdkakahgpfinojokob

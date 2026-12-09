---
title: 'cloudflare-transform-via-url-injection: Cloudflare Transform via URL - Image Injection'
cve: ''
severity: ''
type: ''
vendor: ''
product: Cloudflare
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/cloudflare-rocketloader-htmli.yaml
biupoc_url: https://poc.biu.life/ti/F8CUK3InXLkL2GsZTvQAtqdE1vgge3sPTvI4YXCcFq6urVRiHb614HEEiuZ_oeudP8_7BFxUiZ0ulWx-jpBw-y2R3itUtij-EkZ3hWGzmu7QhR8tnvTFlcOi
references:
- https://www.hckrt.com/hacktivity/ad5e8ea0-78b1-4b6c-a3be-9132a7308e33
- https://s4e.io/tools/cloudflare-transform-via-url-injection-detection-scanner
- https://developers.cloudflare.com/images/optimization/features/
- https://github.com/cloudflare/workers-sdk/issues/8637
- https://community.cloudflare.com/t/how-to-use-transform-via-url-on-cloudflare-hosted-images/621350
- https://medium.com/@sauravkrish59/exploiting-ssrf-via-cloudflare-image-proxy-on-redacted-a32aeb8e6b8c
- https://developers.cloudflare.com/images/optimization/transformations/overview/
- https://community.cloudflare.com/t/image-trasform-via-url-not-working-for-images-stored-in-cloudflare-image-stream/616760
- https://hackerone.com/reports/2545994
- https://macarthur.me/posts/transform-images
---

# cloudflare-transform-via-url-injection: Cloudflare Transform via URL - Image Injection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8CUK3InXLkL2GsZTvQAtqdE1vgge3sPTvI4YXCcFq6urVRiHb614HEEiuZ_oeudP8_7BFxUiZ0ulWx-jpBw-y2R3itUtij-EkZ3hWGzmu7QhR8tnvTFlcOi) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：Cloudflare
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Transform via URL feature in Cloudflare allow attackers to show arbitrary images to the visitor of a crafted URL on the website. This can be used to perform various attacks such as phishing, defacement, etc.

## PoC

```yaml
id: cloudflare-transform-via-url-injection

info:
  name: Cloudflare Transform via URL - Image Injection
  author: j3ssie
  severity: unknown
  description: |
    Transform via URL feature in Cloudflare allow attackers to show arbitrary images to the visitor of a crafted URL on the website. This can be used to perform various attacks such as phishing, defacement, etc.
  remediation: Disable Images → Transformations → “Resize from any origin” setting in Cloudflare console.
  reference:
    - https://developers.cloudflare.com/images/transform-images/transform-via-url/
  metadata:
    verified: true
    max-request: 1
  tags: misconfig,cloudflare,htmli,miscellaneous,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/cdn-cgi/image/width=1000,format=auto/https://raw.githubusercontent.com/simple-icons/simple-icons/develop/icons/cloudflare.svg"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'Cloudflare'
          - '<svg'
          - 'M16.5088 16.8447c.1475-.5068.0908-.9707-.1553-1.3154-.2246-.3164-.6045-.499-1.0615-.5205l-'
          - '1475.5068-.0918.9707.1543 1.3164.2256.3164.6055.498'
        condition: and

      - type: word
        part: header
        words:
          - 'image/svg+xml'

      - type: status
        status:
          - 200
# digest: 490a004630440220559ef961d3ead6110e2d82d29e272cd6d36ffcdc96f69690ca1bfefb45d3ec250220708755146d6c263c242fca462f049ac4579c39c5b2dcfd12861196846a70b34a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cloudflare-transform-via-url-injection-cloudflare-transform-via-url-image-injection.yaml`](../../pocs/2025/2025_cloudflare-transform-via-url-injection-cloudflare-transform-via-url-image-injection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/miscellaneous/cloudflare-rocketloader-htmli.yaml
- https://www.hckrt.com/hacktivity/ad5e8ea0-78b1-4b6c-a3be-9132a7308e33
- https://s4e.io/tools/cloudflare-transform-via-url-injection-detection-scanner
- https://developers.cloudflare.com/images/optimization/features/
- https://github.com/cloudflare/workers-sdk/issues/8637
- https://community.cloudflare.com/t/how-to-use-transform-via-url-on-cloudflare-hosted-images/621350
- https://medium.com/@sauravkrish59/exploiting-ssrf-via-cloudflare-image-proxy-on-redacted-a32aeb8e6b8c
- https://developers.cloudflare.com/images/optimization/transformations/overview/
- https://community.cloudflare.com/t/image-trasform-via-url-not-working-for-images-stored-in-cloudflare-image-stream/616760
- https://hackerone.com/reports/2545994
- https://macarthur.me/posts/transform-images

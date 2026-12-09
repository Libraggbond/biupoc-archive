---
title: 'imageresizer-debug-exposure: ImageResizer Debug - Information Exposure'
cve: ''
severity: 低危
type: ''
vendor: ''
product: ImageResizer
published: '2026-01-08'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/imageresizer-debug-exposure.yaml
biupoc_url: https://poc.biu.life/ti/H1J9E-O9OloDyD1hA9Eg1EXbTOG28yQ-OaDGRReW__4EJECK60D5BNvGn5RRPCKV4q-HHSXStj-ajcte_46qlOrzYnC8Xi7Povfkhz43BZ4
references:
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/imageresizer-debug-exposure.yaml
- https://s4e.io/tools/imageresizer-debug-information-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://imageresizing.net/docs/v4/plugins/diagnostics
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/30e1a4a4d9e63434cd235474ca56ff138931fa49
---

# imageresizer-debug-exposure: ImageResizer Debug - Information Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H1J9E-O9OloDyD1hA9Eg1EXbTOG28yQ-OaDGRReW__4EJECK60D5BNvGn5RRPCKV4q-HHSXStj-ajcte_46qlOrzYnC8Xi7Povfkhz43BZ4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：ImageResizer
- **收录日期**：2026-01-08
- **PoC 状态**：Public

## 描述

The ImageResizer debug endpoint exposes sensitive server configuration and path information.

## PoC

```yaml
id: imageresizer-debug-exposure

info:
  name: ImageResizer Debug - Information Exposure
  author: ritikchaddha
  severity: low
  description: The ImageResizer debug endpoint exposes sensitive server configuration and path information.
  reference:
    - https://world.optimizely.com/blogs/Eric-Pettersson/Dates/2016/4/hide-resizer-debug-ashx-from-your-website/
  metadata:
    verified: true
    max-request: 2
    fofa-query: title="ImageResizer"
  tags: exposure,debug,imageresizer,config,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/resizer.debug.ashx"
      - "{{BaseURL}}/resizer.debug"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "ImageResizer."
          - "Diagnostics"
          - "Configuration:"
          - "Registered plugins:"
        condition: and

      - type: status
        status:
          - 200
# digest: 490a004630440220489d641887e8a3c295b3b02d0f7d95601b9aeb240e35ed34c40206832b14940202205f34dc9e3153dac2ca4ee7a8244c88a0599100061f99c1f71ac088651d6d52e1:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2026/2026_imageresizer-debug-exposure-imageresizer-debug-information-exposure.yaml`](../../pocs/2026/2026_imageresizer-debug-exposure-imageresizer-debug-information-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/imageresizer-debug-exposure.yaml
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/misconfiguration/imageresizer-debug-exposure.yaml
- https://s4e.io/tools/imageresizer-debug-information-exposure-detection-scanner
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.7
- https://imageresizing.net/docs/v4/plugins/diagnostics
- https://github.com/projectdiscovery/nuclei-templates
- https://cve.imfht.com/poc_detail/30e1a4a4d9e63434cd235474ca56ff138931fa49

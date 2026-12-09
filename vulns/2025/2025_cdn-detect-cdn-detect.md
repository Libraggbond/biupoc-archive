---
title: 'cdn-detect: CDN Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: cdn-detect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/cdn-detect.yaml
biupoc_url: https://poc.biu.life/ti/Jo7VMMRZbBhAYa8pdE5EGV_yiH6EFuqwbMgP4f7v63ajf_ZC88sme2P3
references:
- https://github.com/projectdiscovery/cdncheck
- https://github.com/achuacui/cdndetect
- https://www.cdnplanet.com/tools/cdnfinder/
- https://github.com/cisagov/findcdn
- https://github.com/bo0tzz/CDNDetect
- https://github.com/NedkoHristov/cdn-check
- https://lab.skk.moe/cdn/
- https://www.crft.studio/lookup/use-cases/cdn-detector
- https://github.com/turbobytes/cdnfinder
- https://velohost.co.uk/tools/cdn-detector/faq/
---

# cdn-detect: CDN Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Jo7VMMRZbBhAYa8pdE5EGV_yiH6EFuqwbMgP4f7v63ajf_ZC88sme2P3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：cdn-detect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

CDN detection by afrog

## PoC

```yaml
id: cdn-detect

info:
  name: CDN Detect
  author: zan8in
  severity: info
  verified: true
  description: |-
    CDN detection by afrog
  tags: cdn
  created: 2025/05/15

# from https://github.com/chainreactors/templates/blob/f9a28ba2bdac49c3670871d8800f80a873bbc4e5/fingers/http/cdn.yaml
rules:
  r0:
    request:
      method: GET
      path: /
    expressions:
      - '"网宿" != "" && response.raw_header.bcontains(b"WS CDN Server")'
      - '"gocdn" != "" && response.raw_header.ibcontains(b"GOCDN")'
      - '"cdn-cache-server" != "" && response.raw_header.ibcontains(b"Cdn Cache Server")'
      - '"阿里云cdn" != "" && (response.raw_header.bcontains(b"cdn.aliyuncs.com") || response.raw_header.bcontains(b"x-swift-cachetime"))'
      - '"加速乐CDN" != "" && response.raw_header.bcontains("jiasule")'
      - '"百度cdn" != "" && response.raw_header.bcontains(b"libs.baidu.com")'
      - '"powercdn" != "" && response.raw_header.bcontains("Powercdn")'
      - '"七牛cdn" != "" && (response.raw_header.bcontains(b"cdn.staticfile.org") || response.raw_header.bcontains(b"X-Qiniu-Zone"))'
      - '"maxcdn" != "" && response.raw_header.bcontains(b"NetDNA")'
      - '"加速乐" != "" && response.raw_header.bcontains(b"__jsluid")'
      - '"腾讯云CDN" != "" && response.raw_header.bcontains(b"X-NWS-LOG-UUID")'
      - '"天翼云cdn" != "" && response.raw_header.bcontains(b"hotload rechange server uri format error")'

  r1:
    request:
      method: GET
      path: /
      follow_redirects: true
    expressions:
      - '"网宿" != "" && response.raw_header.bcontains(b"WS CDN Server")'
      - '"gocdn" != "" && response.raw_header.ibcontains(b"GOCDN")'
      - '"cdn-cache-server" != "" && response.raw_header.ibcontains(b"Cdn Cache Server")'
      - '"阿里云cdn" != "" && (response.raw_header.bcontains(b"cdn.aliyuncs.com") || response.raw_header.bcontains(b"x-swift-cachetime"))'
      - '"加速乐CDN" != "" && response.raw_header.bcontains("jiasule")'
      - '"百度cdn" != "" && response.raw_header.bcontains(b"libs.baidu.com")'
      - '"powercdn" != "" && response.raw_header.bcontains("Powercdn")'
      - '"七牛cdn" != "" && (response.raw_header.bcontains(b"cdn.staticfile.org") || response.raw_header.bcontains(b"X-Qiniu-Zone"))'
      - '"maxcdn" != "" && response.raw_header.bcontains(b"NetDNA")'
      - '"加速乐" != "" && response.raw_header.bcontains(b"__jsluid")'
      - '"腾讯云CDN" != "" && response.raw_header.bcontains(b"X-NWS-LOG-UUID")'
      - '"天翼云cdn" != "" && response.raw_header.bcontains(b"hotload rechange server uri format error")'

expression: r0() || r1()
```

独立文件：[`pocs/2025/2025_cdn-detect-cdn-detect.yaml`](../../pocs/2025/2025_cdn-detect-cdn-detect.yaml)


## 参考链接

- 来源：https://github.com/zan8in/afrog/blob/main/pocs/afrog-pocs/fingerprinting/cdn-detect.yaml
- https://github.com/projectdiscovery/cdncheck
- https://github.com/achuacui/cdndetect
- https://www.cdnplanet.com/tools/cdnfinder/
- https://github.com/cisagov/findcdn
- https://github.com/bo0tzz/CDNDetect
- https://github.com/NedkoHristov/cdn-check
- https://lab.skk.moe/cdn/
- https://www.crft.studio/lookup/use-cases/cdn-detector
- https://github.com/turbobytes/cdnfinder
- https://velohost.co.uk/tools/cdn-detector/faq/

---
title: 'imgproxy-unauth: Imgproxy Unauthorized Access'
cve: ''
severity: 低危
type: ''
vendor: evilmartians
product: imgproxy
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/imgproxy-unauth.yaml
biupoc_url: https://poc.biu.life/ti/F_yWqBw0qhPUeAJts2HeYpzI0JubJ9m18Zvs-5uJD2RDnTu7j-YS16MFfuW6nfFDfAiEiPzuX7KIzWBv
references:
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/157148884
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.imgproxy.net/configuration/options
- https://github.com/imgproxy/imgproxy/security/advisories/GHSA-j2hp-6m75-v4j4
- https://www.acunetix.com/vulnerabilities/web/imgproxy-ssrf-cve-2023-30019/
- https://github.com/advisories/GHSA-9x7h-ggc3-xg47
---

# imgproxy-unauth: Imgproxy Unauthorized Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F_yWqBw0qhPUeAJts2HeYpzI0JubJ9m18Zvs-5uJD2RDnTu7j-YS16MFfuW6nfFDfAiEiPzuX7KIzWBv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：imgproxy
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

imgproxy is a fast and secure standalone server for resizing, processing, and converting images.

## PoC

```yaml
id: imgproxy-unauth

info:
  name: Imgproxy Unauthorized Access
  author: userdehghani
  severity: low
  description: |
    imgproxy is a fast and secure standalone server for resizing, processing, and converting images.
  remediation: set IMGPROXY_SECRET environment variable.
  reference:
    - https://docs.imgproxy.net/configuration/options
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H
    cvss-score: 7.5
    cpe: cpe:2.3:a:evilmartians:imgproxy:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"imgproxy"
    product: imgproxy
    vendor: evilmartians
  tags: imgproxy,unauth,misconfig,vuln
variables:
  img_url: 'https://upload.wikimedia.org/wikipedia/commons/thumb/2/2f/Google_2015_logo.svg/375px-Google_2015_logo.svg.png'

http:
  - method: GET
    path:
      - "{{BaseURL}}/_/resize:fill:10:10:0/gravity:sm/plain/{{img_url}}"

    matchers:
      - type: dsl
        dsl:
          - 'status_code==200'
          - 'contains(content_type, "image/png")'
          - '("386116288" == mmh3(base64_py(body)))'
        condition: and
# digest: 490a00463044022025d350b387912ef932d1b8da793775a71549dcbd30d45b9c7023de052bc9905a02201deadb3be8f54f539db3b91bd6a0901a9736680f6a6f39f55ab8071092b8302a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_imgproxy-unauth-imgproxy-unauthorized-access.yaml`](../../pocs/2025/2025_imgproxy-unauth-imgproxy-unauthorized-access.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/imgproxy-unauth.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://mygit.osfipin.com/release/157148884
- https://github.com/projectdiscovery/nuclei-templates
- https://docs.imgproxy.net/configuration/options
- https://github.com/imgproxy/imgproxy/security/advisories/GHSA-j2hp-6m75-v4j4
- https://www.acunetix.com/vulnerabilities/web/imgproxy-ssrf-cve-2023-30019/
- https://github.com/advisories/GHSA-9x7h-ggc3-xg47

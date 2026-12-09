---
title: 'nginx-auto-installer: NginX Auto Installer Exposure'
cve: ''
severity: 低危
type: ''
vendor: nginx
product: nginx auto installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nginx-auto-installer.yaml
biupoc_url: https://poc.biu.life/ti/lou4w2ziQoFUu88SEZk4AJxBMqbOeZ4__9r7uUDCWkE8mtalm8yKohUZ2-ELg21W1sIMXgfiqJHH-YFcpi2KCpFD
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nginx/nginx-auto-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6
---

# nginx-auto-installer: NginX Auto Installer Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lou4w2ziQoFUu88SEZk4AJxBMqbOeZ4__9r7uUDCWkE8mtalm8yKohUZ2-ELg21W1sIMXgfiqJHH-YFcpi2KCpFD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：nginx auto installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

NginX Auto is susceptible to the Installation page exposure due to misconfiguration.

## PoC

```yaml
id: nginx-auto-installer

info:
  name: NginX Auto Installer Exposure
  author: pussycat0x
  severity: low
  description: NginX Auto is susceptible to the Installation page exposure due to misconfiguration.
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"NginX Auto Installer"
  tags: misconfig,nginx,install,exposure,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'NginX Auto Installer'

      - type: status
        status:
          - 200
# digest: 490a00463044022025b21730e00f06eec806d8b9f5b436e39617351143bf86b1673cfc00a3b7af5e02204c13b71c2bc3dbb59758377b71b1f051d485330f3ab4aa6e7e42316d5c497de5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_nginx-auto-installer-nginx-auto-installer-exposure.yaml`](../../pocs/2025/2025_nginx-auto-installer-nginx-auto-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/nginx-auto-installer.yaml
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/nginx/nginx-auto-installer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v9.2.6

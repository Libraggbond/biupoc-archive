---
title: 'xbackbone-installer: XBackBone Installer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: ''
product: XBackBone Installer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/xbackbone-installer.yaml
biupoc_url: https://poc.biu.life/ti/8z52XCJ4CKgPZ-evudpn5vnfD3Kk1lLt3M8ygfjY0bbxbycfjvh6xp9zO7SVD435fAZWpygIeOK4iwm0sDD9Ha7T
references:
- https://s4e.io/tools/xbackbone-installer-web-installer-scanner
- https://xbackbone.app/installation.html
- https://github.com/sergix44/XBackBone/issues/46
- https://xbackbone.app/
- https://github.com/sergix44/xbackbone
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://mygit.osfipin.com/release/157148884
---

# xbackbone-installer: XBackBone Installer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/8z52XCJ4CKgPZ-evudpn5vnfD3Kk1lLt3M8ygfjY0bbxbycfjvh6xp9zO7SVD435fAZWpygIeOK4iwm0sDD9Ha7T) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：XBackBone Installer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Checks for the presence of a XBackBone Installer.

## PoC

```yaml
id: xbackbone-installer

info:
  name: XBackBone Installer - Exposure
  author: DhiyaneshDk
  severity: high
  description: |
    Checks for the presence of a XBackBone Installer.
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"XBackBone Installer"
  tags: install,xbackbone,exposure,misconfig,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/install/"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>XBackBone Installer</title>"

      - type: status
        status:
          - 200
# digest: 4a0a0047304502200d9b43ced2ad926f521352184f1e2b395771c367dec7f81bd39332b0a839cfa0022100bd1893bce3f548f89336ed4f0607bd787363ef641581c2597a95f12b1ec2e02a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_xbackbone-installer-xbackbone-installer-exposure.yaml`](../../pocs/2025/2025_xbackbone-installer-xbackbone-installer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/xbackbone-installer.yaml
- https://s4e.io/tools/xbackbone-installer-web-installer-scanner
- https://xbackbone.app/installation.html
- https://github.com/sergix44/XBackBone/issues/46
- https://xbackbone.app/
- https://github.com/sergix44/xbackbone
- https://www.redpacketsecurity.com/shodan-dorks-dorks-for-shodan-a-powerful-tool-used-to-search-for-internet-connected-devices/
- https://github.com/nullfuzz-pentest/shodan-dorks/blob/main/README.md
- https://mygit.osfipin.com/release/157148884

---
title: 'openshift-installer-panel: OpenShift Assisted Installer Panel - Detect'
cve: ''
severity: 中危
type: ''
vendor: redhat
product: openshift-installer-panel
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openshift-installer-panel.yaml
biupoc_url: https://poc.biu.life/ti/UJ3DTAZJOJNlIg0EDBOmaRaxq_-eDTw0RAQib-DbuLH9epaVdbhU19R7BIZMsW-inxb9c66fcg-ZEaQwwXffwDi0kaaYTcfexBgDFxkctY7ERw
references:
- https://www.scribd.com/document/750003702/nykaa
- https://docs.redhat.com/en/documentation/assisted_installer_for_openshift_container_platform/2026/html-single/installing_openshift_container_platform_with_the_assisted_installer/index
- https://www.redhat.com/en/blog/how-to-use-the-openshift-assisted-installer
- https://github.com/openshift/assisted-installer
- https://github.com/openshift/assisted-service
- https://console.redhat.com/openshift/assisted-installer/clusters/~new
---

# openshift-installer-panel: OpenShift Assisted Installer Panel - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UJ3DTAZJOJNlIg0EDBOmaRaxq_-eDTw0RAQib-DbuLH9epaVdbhU19R7BIZMsW-inxb9c66fcg-ZEaQwwXffwDi0kaaYTcfexBgDFxkctY7ERw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：openshift-installer-panel
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

OpenShift Assisted Installer panel was detected.

## PoC

```yaml
id: openshift-installer-panel

info:
  name: OpenShift Assisted Installer Panel - Detect
  author: DhiyaneshDk
  severity: medium
  description: OpenShift Assisted Installer panel was detected.
  classification:
    cvss-metrics: CVSS:3.1/AV:N/AC:H/PR:L/UI:R/S:U/C:L/I:L/A:L
    cvss-score: 4.6
    cwe-id: CWE-284
    cpe: cpe:2.3:a:redhat:openshift_assisted_installer:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    shodan-query: title:"OpenShift Assisted Installer"
    product: openshift_assisted_installer
    vendor: redhat
  tags: panel,openshift,cluster,misconfig,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/clusters'

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - 'OpenShift Assisted Installer'

      - type: word
        part: header
        words:
          - 'text/html'

      - type: status
        status:
          - 200
# digest: 4a0a00473045022036e229dc3aa8c667e3c48edd636be0689fb08551b0c58888a1b20db94e39a2c7022100e890df701d976a47eb0b8ad0fb2d9e3d4cf65d315ca6b683667df8200d05e1a6:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_openshift-installer-panel-openshift-assisted-installer-panel-detect.yaml`](../../pocs/2025/2025_openshift-installer-panel-openshift-assisted-installer-panel-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/openshift-installer-panel.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://docs.redhat.com/en/documentation/assisted_installer_for_openshift_container_platform/2026/html-single/installing_openshift_container_platform_with_the_assisted_installer/index
- https://www.redhat.com/en/blog/how-to-use-the-openshift-assisted-installer
- https://github.com/openshift/assisted-installer
- https://github.com/openshift/assisted-service
- https://console.redhat.com/openshift/assisted-installer/clusters/~new

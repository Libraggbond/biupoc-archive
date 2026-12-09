---
title: 'kace-sma-installer: KACE Systems Management Appliance - Installer'
cve: ''
severity: 高危
type: ''
vendor: quest
product: KACE Systems Management Appliance
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/kace-sma-installer.yaml
biupoc_url: https://poc.biu.life/ti/2F1NgjdmgfkhQjgVYwA6T8nRzHnGoLatTw50K4uo6o-ut10ftX4yJqlcKDsVZXDJzON-V47NLcOESjudE7QVToiAHIg2DYM0wMUPIiRO3GOXnHY
references:
- https://support.quest.com/kace-systems-management-appliance/14.1/download-new-releases
- https://support.quest.com/download-install-detail/6142552
- https://support.quest.com/kace-systems-management-appliance/13.2/download-new-releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://docs.kacecloud.com/Managing%20Apps/t_InstallKACEAgent4Win.htm
- https://support.quest.com/technical-documents/kace-systems-management-appliance/14.0%20common%20documents/kace-service-desk-administrator-guide/151
- https://www.quest.com/register/74480/
- https://cve.imfht.com/poc_detail/7e1241eee427ad2f5e0adcdc6fb8ce328d96d24a
---

# kace-sma-installer: KACE Systems Management Appliance - Installer

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2F1NgjdmgfkhQjgVYwA6T8nRzHnGoLatTw50K4uo6o-ut10ftX4yJqlcKDsVZXDJzON-V47NLcOESjudE7QVToiAHIg2DYM0wMUPIiRO3GOXnHY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：KACE Systems Management Appliance
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The exposure of the KACE Systems Management Appliance’s installer interface through the /common/setup.php endpoint allowed unauthorized access to the system setup wizard. This interface was publicly accessible when it should have been restricted, potentially granting attackers the ability to initiate or manipulate the setup process, leading to system compromise or unauthorized configuration changes.

## PoC

```yaml
id: kace-sma-installer

info:
  name: KACE Systems Management Appliance - Installer
  author: ritikchaddha
  severity: high
  description: |
    The exposure of the KACE Systems Management Appliance’s installer interface through the /common/setup.php endpoint allowed unauthorized access to the system setup wizard. This interface was publicly accessible when it should have been restricted, potentially granting attackers the ability to initiate or manipulate the setup process, leading to system compromise or unauthorized configuration changes.
  metadata:
    verified: true
    max-request: 1
    vendor: quest
    product: kace_systems_management_appliance
    fofa-query: icon_hash="-463230636" && body="setup"
  tags: kace,sma,installer,exposure,quest,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/common/setup.php"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "Initial Setup"
          - "setup_wizard"
          - "KACE"
        condition: and
        case-insensitive: true

      - type: status
        status:
          - 200
# digest: 4b0a00483046022100c811bc9f54dc457d2f2b933fdb4e1a64d6f180c13209e7ed7b1f85b72729fb79022100fc125b0cc19fe3fb9ac1892f7d2b48689058fb47d23192810064dd3d31360a1e:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kace-sma-installer-kace-systems-management-appliance-installer.yaml`](../../pocs/2025/2025_kace-sma-installer-kace-systems-management-appliance-installer.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/kace-sma-installer.yaml
- https://support.quest.com/kace-systems-management-appliance/14.1/download-new-releases
- https://support.quest.com/download-install-detail/6142552
- https://support.quest.com/kace-systems-management-appliance/13.2/download-new-releases
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.3.1
- https://docs.kacecloud.com/Managing%20Apps/t_InstallKACEAgent4Win.htm
- https://support.quest.com/technical-documents/kace-systems-management-appliance/14.0%20common%20documents/kace-service-desk-administrator-guide/151
- https://www.quest.com/register/74480/
- https://cve.imfht.com/poc_detail/7e1241eee427ad2f5e0adcdc6fb8ce328d96d24a

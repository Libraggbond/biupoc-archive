---
title: 'security-notification-disabled: Security Center Notifications - Disabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Security Center
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/security-center/security-notification-disabled.yaml
biupoc_url: https://poc.biu.life/ti/zq9hlzpNCCCWt26Q4Ot3PypVnn3KnfPhqZveVWUFSE9b4w5iFh2Fty9kYfO3MVi6lZLURMC3XZ97UUrc4RLCMR-FjjH1xYRX2c5QX7s
references:
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/windows-defender-security-center/wdsc-hide-notifications
- https://www.elevenforum.com/t/enable-or-disable-all-windows-security-notifications-in-windows-11.13321/
- https://detection.fyi/sigmahq/sigma/windows/registry/registry_set/registry_set_disable_security_center_notifications/
- https://www.tenforums.com/tutorials/105486-enable-disable-notifications-windows-security-windows-10-a.html
- https://www.askvg.com/fix-disable-turn-on-windows-security-center-service-notification-in-windows-10/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.kapilarya.com/enable-disable-windows-security-threat-protection-notifications
- https://forums.mydigitallife.net/threads/how-to-disable-windows-security-center-notification-about-devices-safety.87822/
---

# security-notification-disabled: Security Center Notifications - Disabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zq9hlzpNCCCWt26Q4Ot3PypVnn3KnfPhqZveVWUFSE9b4w5iFh2Fty9kYfO3MVi6lZLURMC3XZ97UUrc4RLCMR-FjjH1xYRX2c5QX7s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Security Center
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Notifications for Alibaba Security Center are disabled, which may result in missed alerts for critical security events.

## PoC

```yaml
id: security-notification-disabled

info:
  name: Security Center Notifications - Disabled
  author: DhiyaneshDK
  severity: medium
  description: |
    Notifications for Alibaba Security Center are disabled, which may result in missed alerts for critical security events.
  reference:
    - https://www.alibabacloud.com/help/en/security-center/user-guide/use-the-notification-feature
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/alibaba-cloud/AlibabaCloud-SecurityCenter/enable-high-risk-item-notifications.html
  metadata:
    max-request: 1
    verified: true
  tags: cloud,devops,aliyun,alibaba,alibaba-cloud-config,security-center

variables:
  region: "cn-hangzhou"

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      aliyun sas DescribeNoticeConfig --region $region

    matchers:
      - type: word
        words:
          - '"Route": 0'
          - '"Project":'
        condition: and

    extractors:
      - type: json
        name: noticeconfiglist
        internal: true
        json:
          - '.NoticeConfigList | map(select(.Route == 0) | .Project)'

      - type: dsl
        dsl:
          - '"Project: " + noticeconfiglist + " Security Center Notifications are Disabled"'
# digest: 4b0a00483046022100827955f622c0bbf7651c3c6b3431aff9f25ede363c0cac2721eda13d5726a5a4022100d2a8d1e0a7c64807f03223acd88f50250a91ee5437866f68ed7a6731a291712c:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_security-notification-disabled-security-center-notifications-disabled.yaml`](../../pocs/2025/2025_security-notification-disabled-security-center-notifications-disabled.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/alibaba/security-center/security-notification-disabled.yaml
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/system-security/windows-defender-security-center/wdsc-hide-notifications
- https://www.elevenforum.com/t/enable-or-disable-all-windows-security-notifications-in-windows-11.13321/
- https://detection.fyi/sigmahq/sigma/windows/registry/registry_set/registry_set_disable_security_center_notifications/
- https://www.tenforums.com/tutorials/105486-enable-disable-notifications-windows-security-windows-10-a.html
- https://www.askvg.com/fix-disable-turn-on-windows-security-center-service-notification-in-windows-10/
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.1
- https://www.kapilarya.com/enable-disable-windows-security-threat-protection-notifications
- https://forums.mydigitallife.net/threads/how-to-disable-windows-security-center-notification-about-devices-safety.87822/

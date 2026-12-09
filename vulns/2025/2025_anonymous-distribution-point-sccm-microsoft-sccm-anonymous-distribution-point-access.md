---
title: 'anonymous-distribution-point-sccm: Microsoft SCCM - Anonymous Distribution Point Access'
cve: ''
severity: 中危
type: ''
vendor: microsoft
product: Microsoft SCCM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/anonymous-distribution-point-sccm.yaml
biupoc_url: https://poc.biu.life/ti/rR-6PoDKqM99Ca8GQ3c-nGqxyGXRIsVNQ09fbPC75tGjxHwrPfnLE6rDXzm4OiGVCfmP2u2fvaP7RvyplNG7FxyS_fP54XFARyyYrznBxt-BZYAqru2bGdDiirLhKA
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/anonymous-distribution-point-sccm.yaml
- https://synacktiv.com/publications/sccmsecretspy-exploiting-sccm-policies-distribution-for-credentials-harvesting-initial
- https://learn.microsoft.com/en-us/intune/configmgr/core/servers/deploy/configure/install-and-configure-distribution-points
- https://dekac.weebly.com/blog/distribution-point-properties-allow-clients-to-connect-anonymously
- https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/communications-between-endpoints
- https://www.thehacker.recipes/ad/movement/sccm-mecm/privilege-escalation/credential-harvesting
- https://learn.microsoft.com/en-us/answers/questions/996652/enhanced-http-and-anynomous-client-access-precheck
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-sccm-primarysiteserver-and-distributionpoint
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/enhanced-http
---

# anonymous-distribution-point-sccm: Microsoft SCCM - Anonymous Distribution Point Access

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rR-6PoDKqM99Ca8GQ3c-nGqxyGXRIsVNQ09fbPC75tGjxHwrPfnLE6rDXzm4OiGVCfmP2u2fvaP7RvyplNG7FxyS_fP54XFARyyYrznBxt-BZYAqru2bGdDiirLhKA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Microsoft SCCM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microsoft System Center Configuration Manager (SCCM) can be configured to allow anonymous access to its distribution points.This can lead to sensitive data exposure and information gathering by unauthorized users.This misconfiguration is exploitable only via HTTP.

## PoC

```yaml
id: anonymous-distribution-point-sccm

info:
  name: Microsoft SCCM - Anonymous Distribution Point Access
  author: matejsmycka
  severity: medium
  description: |
    Microsoft System Center Configuration Manager (SCCM) can be configured to allow anonymous access to its distribution points.This can lead to sensitive data exposure and information gathering by unauthorized users.This misconfiguration is exploitable only via HTTP.
  reference:
    - https://www.synacktiv.com/en/publications/sccmsecretspy-exploiting-sccm-policies-distribution-for-credentials-harvesting-initial
    - https://github.com/badsectorlabs/sccm-http-looter
    - https://learn.microsoft.com/en-us/intune/configmgr/core/servers/deploy/configure/install-and-configure-distribution-points
  tags: misconfig,microsoft,sccm,anonymous,distribution-point,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/SMS_DP_SMSPKG$/Datalib"
      - "{{BaseURL}}:80/SMS_DP_SMSPKG$/Datalib"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: regex
        regex:
          - '/SMS_DP_SMSPKG\$\/Datalib/([0-9a-z-]+)\.INI'

      - type: status
        status:
          - 200
# digest: 490a0046304402207339034bad349c30ea89d79c0876db322f6dad37a1cf79e74f646999ddfeaca70220014ae4065ecb8f96624240a55c92bbbfd1546f78849743cf72b20677d7e341a3:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_anonymous-distribution-point-sccm-microsoft-sccm-anonymous-distribution-point-access.yaml`](../../pocs/2025/2025_anonymous-distribution-point-sccm-microsoft-sccm-anonymous-distribution-point-access.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/microsoft/anonymous-distribution-point-sccm.yaml
- https://synacktiv.com/publications/sccmsecretspy-exploiting-sccm-policies-distribution-for-credentials-harvesting-initial
- https://learn.microsoft.com/en-us/intune/configmgr/core/servers/deploy/configure/install-and-configure-distribution-points
- https://dekac.weebly.com/blog/distribution-point-properties-allow-clients-to-connect-anonymously
- https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/communications-between-endpoints
- https://www.thehacker.recipes/ad/movement/sccm-mecm/privilege-escalation/credential-harvesting
- https://learn.microsoft.com/en-us/answers/questions/996652/enhanced-http-and-anynomous-client-access-precheck
- https://www.netexec.wiki/smb-protocol/enumeration/enumerate-sccm-primarysiteserver-and-distributionpoint
- https://github.com/projectdiscovery/nuclei-templates
- https://learn.microsoft.com/en-us/intune/configmgr/core/plan-design/hierarchy/enhanced-http

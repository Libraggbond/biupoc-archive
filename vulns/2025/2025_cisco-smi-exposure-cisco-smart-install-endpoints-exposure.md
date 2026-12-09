---
title: 'cisco-smi-exposure: Cisco Smart Install Endpoints Exposure'
cve: ''
severity: 中危
type: ''
vendor: cisco
product: Cisco Smart Install
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/cisco-smi-exposure.yaml
biupoc_url: https://poc.biu.life/ti/KLQXGeqjgR2OcoSoywrG8wwoHnJoBAYMKAjLVQ76oT-ScxSd0FEqFwzNiJ-jQKX4e9R3BNurSiSTo2xAvctP8hujvsOiwF7MDAo2
references:
- https://www.rapid7.com/blog/post/2017/09/20/cisco-smart-install-exposure/
- https://blogs.cisco.com/security/cisco-psirt-mitigating-and-detecting-potential-abuse-of-cisco-smart-install-feature
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi2.html
- https://www.rapid7.com/blog/post/2018/03/29/cisco-smart-install-smi-remote-code-execution-what-you-need-to-know/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20170214-smi
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-cisco-smart-install-report/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi.html
- https://media.defense.gov/2019/Jul/16/2002157833/-1/-1/0/CSA-CISCO-SMART-INSTALL-PROTOCOL-MISUSE.PDF
- https://www.nsa.gov/portals/75/documents/what-we-do/cybersecurity/professional-resources/orn-cisco-smart-install.pdf
- https://smartermsp.com/cybersecurity-threat-advisory-cisco-smart-install-vulnerability/
---

# cisco-smi-exposure: Cisco Smart Install Endpoints Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KLQXGeqjgR2OcoSoywrG8wwoHnJoBAYMKAjLVQ76oT-ScxSd0FEqFwzNiJ-jQKX4e9R3BNurSiSTo2xAvctP8hujvsOiwF7MDAo2) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Cisco Smart Install
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Cisco Smart Install endpoints were discovered. Exposure of SMI to untrusted networks could allow complete compromise of the switch.

## PoC

```yaml
id: cisco-smi-exposure

info:
  name: Cisco Smart Install Endpoints Exposure
  author: dwisiswant0
  severity: medium
  description: Cisco Smart Install endpoints were discovered. Exposure of SMI to untrusted networks could allow complete compromise of the switch.
  reference:
    - https://blog.talosintelligence.com/2017/02/cisco-coverage-for-smart-install-client.html
    - https://blogs.cisco.com/security/cisco-psirt-mitigating-and-detecting-potential-abuse-of-cisco-smart-install-feature
    - https://tools.cisco.com/security/center/content/CiscoSecurityResponse/cisco-sr-20170214-smi
    - https://github.com/Cisco-Talos/smi_check/blob/master/smi_check.py#L52-L53
    - https://github.com/Sab0tag3d/SIET
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N
    cvss-score: 5.3
    cwe-id: CWE-200
  metadata:
    max-request: 1
  tags: network,cisco,smi,exposure,tcp,discovery

tcp:
  - inputs:
      - data: "000000010000000100000004000000080000000100000000"
        type: hex

    host:
      - "{{Hostname}}"
    port: 4786

    matchers:
      - type: word
        encoding: hex
        words:
          - "000000040000000000000003000000080000000100000000"
# digest: 490a0046304402201ba0ed650decf39c5b4e79fbb466a3e659807eb96205ec4aed6b771860c2dd3a022041b21fcf758be254321b4fa0c7c8d951b25d58b278f314d7305041dc7efc4afa:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_cisco-smi-exposure-cisco-smart-install-endpoints-exposure.yaml`](../../pocs/2025/2025_cisco-smi-exposure-cisco-smart-install-endpoints-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/network/exposures/cisco-smi-exposure.yaml
- https://www.rapid7.com/blog/post/2017/09/20/cisco-smart-install-exposure/
- https://blogs.cisco.com/security/cisco-psirt-mitigating-and-detecting-potential-abuse-of-cisco-smart-install-feature
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi2.html
- https://www.rapid7.com/blog/post/2018/03/29/cisco-smart-install-smi-remote-code-execution-what-you-need-to-know/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-20170214-smi
- https://www.shadowserver.org/what-we-do/network-reporting/accessible-cisco-smart-install-report/
- https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-20180328-smi.html
- https://media.defense.gov/2019/Jul/16/2002157833/-1/-1/0/CSA-CISCO-SMART-INSTALL-PROTOCOL-MISUSE.PDF
- https://www.nsa.gov/portals/75/documents/what-we-do/cybersecurity/professional-resources/orn-cisco-smart-install.pdf
- https://smartermsp.com/cybersecurity-threat-advisory-cisco-smart-install-vulnerability/

---
title: 'connectwise-setup: ConnectWise Setup Wizard - Exposure'
cve: ''
severity: 高危
type: ''
vendor: connectwise
product: ConnectWise Setup Wizard
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/connectwise-setup.yaml
biupoc_url: https://poc.biu.life/ti/3__O7wuUfQT94nhOYu2JVCg8QRvvYMaeHP6NZ0IlS1dCrjMQQDQ-_SqxFjaMHy-rmaT82KhmZXRf1qHn7vLNaJyuuhZ4Aw
references:
- https://www.picussecurity.com/resource/blog/cve-2024-1709-cve-2024-1708-connectwise-screenconnect-vulnerability-exploitations
- https://horizon3.ai/attack-research/attack-blogs/connectwise-screenconnect-auth-bypass-deep-dive/
- https://www.huntress.com/blog/a-catastrophe-for-control-understanding-the-screenconnect-authentication-bypass
- https://www.connectwise.com/company/trust/advisories
- https://unit42.paloaltonetworks.com/connectwise-threat-brief-cve-2024-1708-cve-2024-1709/
- https://www.rapid7.com/blog/post/2024/02/20/etr-high-risk-vulnerabilities-in-connectwise-screenconnect/
- https://www.zscaler.com/blogs/security-research/multiple-vulnerabilities-found-connectwise-screenconnect
- https://guardz.com/blog/cyber-threat-alert-severe-vulnerability-in-connectwise-screenconnect-exploited/
- https://www.connectwise.com/blog/responding-to-screenconnect-vulnerability
- https://www.scribd.com/document/750003702/nykaa
---

# connectwise-setup: ConnectWise Setup Wizard - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3__O7wuUfQT94nhOYu2JVCg8QRvvYMaeHP6NZ0IlS1dCrjMQQDQ-_SqxFjaMHy-rmaT82KhmZXRf1qHn7vLNaJyuuhZ4Aw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：ConnectWise Setup Wizard
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: connectwise-setup

info:
  name: ConnectWise Setup Wizard - Exposure
  author: DhiyaneshDk
  severity: high
  classification:
    cpe: cpe:2.3:a:connectwise:control:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 1
    vendor: connectwise
    product: control
    shodan-query: html:"ContentPanel SetupWizard"
  tags: misconfig,exposure,install,connectwise,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/SetupWizard.aspx"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "SetupWizardPage"
          - "ContentPanel SetupWizard"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100e1ad5809c9fc72bb4d5db5d38c8195c03347ec03e66b141ad79d27c747fcb5800220534f0177354760c3cdadbce71915c8723682204b9683af5f4bdbbd167a2a0fde:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_connectwise-setup-connectwise-setup-wizard-exposure.yaml`](../../pocs/2025/2025_connectwise-setup-connectwise-setup-wizard-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/installer/connectwise-setup.yaml
- https://www.picussecurity.com/resource/blog/cve-2024-1709-cve-2024-1708-connectwise-screenconnect-vulnerability-exploitations
- https://horizon3.ai/attack-research/attack-blogs/connectwise-screenconnect-auth-bypass-deep-dive/
- https://www.huntress.com/blog/a-catastrophe-for-control-understanding-the-screenconnect-authentication-bypass
- https://www.connectwise.com/company/trust/advisories
- https://unit42.paloaltonetworks.com/connectwise-threat-brief-cve-2024-1708-cve-2024-1709/
- https://www.rapid7.com/blog/post/2024/02/20/etr-high-risk-vulnerabilities-in-connectwise-screenconnect/
- https://www.zscaler.com/blogs/security-research/multiple-vulnerabilities-found-connectwise-screenconnect
- https://guardz.com/blog/cyber-threat-alert-severe-vulnerability-in-connectwise-screenconnect-exploited/
- https://www.connectwise.com/blog/responding-to-screenconnect-vulnerability
- https://www.scribd.com/document/750003702/nykaa

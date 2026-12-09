---
title: 'azure-takeover-detection: Microsoft Azure Takeover Detection'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: Microsoft Azure Takeover Detection
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/azure-takeover-detection.yaml
biupoc_url: https://poc.biu.life/ti/yCdNRMqYKv_xRk9vBAF8vEnRGSGYzWI6DpZPS0MZ73J92memtDC0iJrKJU_qsWtpd23ANaqtVM18XMF3r0877bbrcmKlL4o
references:
- https://github.com/1in9e/my-nuclei-templates/blob/main/azure-takeover-detection.yml
- https://github.com/projectdiscovery/nuclei-templates/issues/8307
- https://github.com/niteshmmgupta/cloudapp.azure.com-subdomain-takeover
- https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover
- https://www.stratussecurity.com/post/azure-subdomain-takeover-guide
- https://learn.microsoft.com/en-us/azure/app-service/reference-dangling-subdomain-prevention
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/35
- https://www.keytos.io/blog/2022/05/01/azuredomains/
- https://www.cloudvulndb.org/azure-subdomain-takeover
- https://cystack.net/research/subdomain-takeover-chapter-two-azure-services
- https://www.binarysecurity.no/posts/2022/11/azure-devops-takeover
- https://medium.com/@damaidec/subdomain-take-over-on-azurewebsite-7fd9481fa15e
- https://padsalatushal.medium.com/subdomain-takeover-in-azure-trafficmanager-for-fun-profit-09c858ca3d0e
- https://subdomainchecker.com/subdomain-takeover/azure
---

# azure-takeover-detection: Microsoft Azure Takeover Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yCdNRMqYKv_xRk9vBAF8vEnRGSGYzWI6DpZPS0MZ73J92memtDC0iJrKJU_qsWtpd23ANaqtVM18XMF3r0877bbrcmKlL4o) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Microsoft Azure Takeover Detection
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Microsoft Azure is vulnerable to subdomain takeover attacks. Subdomain takeovers are a common, high-severity threat for organizations that regularly create and delete many resources. A subdomain takeover can occur when a D>

## PoC

```yaml
id: azure-takeover-detection

info:
  name: Microsoft Azure Takeover Detection
  author: pdteam
  severity: high
  description: Microsoft Azure is vulnerable to subdomain takeover attacks. Subdomain takeovers are a common, high-severity threat for organizations that regularly create and delete many resources. A subdomain takeover can occur when a D>
  reference:
    - https://godiego.co/posts/STO/
    - https://docs.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover
    - https://cystack.net/research/subdomain-takeover-chapter-two-azure-services/
  classification:
    cvss-metrics: CVSS:3.0/AV:N/AC:L/PR:N/UI:N/S:C/C:L/I:L/A:N
    cvss-score: 7.2
    cwe-id: CWE-404
  metadata:
    max-request: 1
  tags: dns,takeover,azure,discovery

dns:
  - name: "{{FQDN}}"
    type: A

    matchers-condition: and
    matchers:
      - type: word
        words:
          - NXDOMAIN
      - type: dsl
        dsl:
          - 'contains(cname, "azure-api.net")'
          - 'contains(cname, "azure-mobile.net")'
          - 'contains(cname, "azurecontainer.io")'
          - 'contains(cname, "azurecr.io")'
          - 'contains(cname, "azuredatalakestore.net")'
          - 'contains(cname, "azureedge.net")'
          - 'contains(cname, "azurefd.net")'
          - 'contains(cname, "azurehdinsight.net")'
          - 'contains(cname, "azurewebsites.net")'
          - 'contains(cname, "azurewebsites.windows.net")'
          - 'contains(cname, "blob.core.windows.net")'
          - 'contains(cname, "cloudapp.azure.com")'
          - 'contains(cname, "database.windows.net")'
          - 'contains(cname, "redis.cache.windows.net")'
          - 'contains(cname, "search.windows.net")'
          - 'contains(cname, "servicebus.windows.net")'
          - 'contains(cname, "trafficmanager.net")'
          - 'contains(cname, "visualstudio.com")'
          - 'contains(cname, "web.core.windows.net")'
    extractors:
      - type: dsl
        dsl:
          - cname
# digest: 490a0046304402205c817606f9ab5e9a0c5123c6305e9ffcb9aca3cea193965a883b8c57fe652a22022051050dd472f9b766905aa99037d38114b9d1e3af28cf214413bcc8dd62bb2e5d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_azure-takeover-detection-microsoft-azure-takeover-detection.yaml`](../../pocs/2025/2025_azure-takeover-detection-microsoft-azure-takeover-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/dns/azure-takeover-detection.yaml
- https://github.com/1in9e/my-nuclei-templates/blob/main/azure-takeover-detection.yml
- https://github.com/projectdiscovery/nuclei-templates/issues/8307
- https://github.com/niteshmmgupta/cloudapp.azure.com-subdomain-takeover
- https://learn.microsoft.com/en-us/azure/security/fundamentals/subdomain-takeover
- https://www.stratussecurity.com/post/azure-subdomain-takeover-guide
- https://learn.microsoft.com/en-us/azure/app-service/reference-dangling-subdomain-prevention
- https://github.com/EdOverflow/can-i-take-over-xyz/issues/35
- https://www.keytos.io/blog/2022/05/01/azuredomains/
- https://www.cloudvulndb.org/azure-subdomain-takeover
- https://cystack.net/research/subdomain-takeover-chapter-two-azure-services
- https://www.binarysecurity.no/posts/2022/11/azure-devops-takeover
- https://medium.com/@damaidec/subdomain-take-over-on-azurewebsite-7fd9481fa15e
- https://padsalatushal.medium.com/subdomain-takeover-in-azure-trafficmanager-for-fun-profit-09c858ca3d0e
- https://subdomainchecker.com/subdomain-takeover/azure

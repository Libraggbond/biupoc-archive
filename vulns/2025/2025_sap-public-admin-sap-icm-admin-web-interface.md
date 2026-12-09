---
title: 'sap-public-admin: SAP ICM Admin Web Interface'
cve: ''
severity: 低危
type: ''
vendor: ''
product: SAP ICM
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sap/sap-public-admin.yaml
biupoc_url: https://poc.biu.life/ti/6ncUcK4_NgbAiBQue8ptmKs5wVjxf8PkG0h3m_ALLze--OArq5FL8Rs0PIMz7zS3y85mCz7CXnPaH_Le8c5dAYQM
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sap/sap-public-admin.yaml
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4b/c1cd5cfb0050e9e10000000a15822b/content.htm
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/48/80f7f674973ff6e10000000a42189c/content.htm
- https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
- https://community.sap.com/t5/additional-blog-posts-by-members/web-admin-interface-icm-amp-web-dispatcher-monitoring/ba-p/12907998
- https://s4e.io/tools/sap-icm-admin-web-interface-security-misconfiguration-scanner
- https://community.sap.com/t5/technology-blog-posts-by-members/internet-communication-manager-admin-page-issue-in-sap/ba-p/14038688
- https://securitybridge.com/sap-vulnerability/how-to-secure-the-sap-icm/
- https://userapps.support.sap.com/sap/support/knowledge/en/3454950
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/48/80c48a109a1b5ae10000000a42189c/content.htm
---

# sap-public-admin: SAP ICM Admin Web Interface

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6ncUcK4_NgbAiBQue8ptmKs5wVjxf8PkG0h3m_ALLze--OArq5FL8Rs0PIMz7zS3y85mCz7CXnPaH_Le8c5dAYQM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：SAP ICM
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The SAP ICM (Internet Communication Manager) admin monitor interface is often set to public and can be accessed without authentication. The interface discloses version information about the underlying operating system, a brief SAP patch level overview, running services including their corresponding ports and more.

## PoC

```yaml
id: sap-public-admin

info:
  name: SAP ICM Admin Web Interface
  author: t3l3machus
  severity: low
  description: The SAP ICM (Internet Communication Manager) admin monitor interface is often set to public and can be accessed without authentication. The interface discloses version information about the underlying operating system, a brief SAP patch level overview, running services including their corresponding ports and more.
  reference:
    - https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
  metadata:
    verified: true
    max-request: 1
    shodan-query: html:"SAP"
  tags: sap,misconfig,admin,dashboard,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/sap/admin/public/index.html"

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "<title>Administration</title>"
          - "sap.ui"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a00473045022052d411e1e49890bf3a973323fd65f68b305a7dd597eab730ca17573b7ff776c6022100e202fb8ddda8826f95ed368f91034c2f115bf9257f7a73b3daab358978c88a15:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sap-public-admin-sap-icm-admin-web-interface.yaml`](../../pocs/2025/2025_sap-public-admin-sap-icm-admin-web-interface.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sap/sap-public-admin.yaml
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/4b/c1cd5cfb0050e9e10000000a15822b/content.htm
- https://help.sap.com/doc/saphelp_nw73ehp1/7.31.19/en-US/48/80f7f674973ff6e10000000a42189c/content.htm
- https://www.saptechnicalguru.com/information-disclosure-sap-web-administration-interface/
- https://community.sap.com/t5/additional-blog-posts-by-members/web-admin-interface-icm-amp-web-dispatcher-monitoring/ba-p/12907998
- https://s4e.io/tools/sap-icm-admin-web-interface-security-misconfiguration-scanner
- https://community.sap.com/t5/technology-blog-posts-by-members/internet-communication-manager-admin-page-issue-in-sap/ba-p/14038688
- https://securitybridge.com/sap-vulnerability/how-to-secure-the-sap-icm/
- https://userapps.support.sap.com/sap/support/knowledge/en/3454950
- https://help.sap.com/doc/saphelp_nw74/7.4.16/en-US/48/80c48a109a1b5ae10000000a42189c/content.htm

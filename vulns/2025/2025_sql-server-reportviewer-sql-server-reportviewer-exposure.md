---
title: 'sql-server-reportviewer: SQL Server ReportViewer - Exposure'
cve: ''
severity: 高危
type: ''
vendor: microsoft
product: SQL Server ReportViewer
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sql-server-report-viewer.yaml
biupoc_url: https://poc.biu.life/ti/uRfqwXpVnUD-RCwxITy-bJiIBWu_o0aoIJKk33ocKi3F8GKUokobMFyH8ogiMoLuTiEhv8hLrrAlDvIgThCpuyVb9aVAnnPGzg
references:
- https://www.scribd.com/document/750003702/nykaa
- https://www.mdsec.co.uk/2020/02/cve-2020-0618-rce-in-sql-server-reporting-services-ssrs/
- https://learn.microsoft.com/en-us/sql/reporting-services/application-integration/integrating-reporting-services-using-reportviewer-controls-get-started?view=sql-server-ver17
- https://learn.microsoft.com/en-us/sql/reporting-services/application-integration/integrating-reporting-services-using-reportviewer-controls?view=sql-server-ver17
- https://odetocode.com/articles/128.aspx
- https://www.mssqltips.com/sqlservertip/3360/sql-server-reporting-services-reportviewer-control-for-windows-applications/
---

# sql-server-reportviewer: SQL Server ReportViewer - Exposure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uRfqwXpVnUD-RCwxITy-bJiIBWu_o0aoIJKk33ocKi3F8GKUokobMFyH8ogiMoLuTiEhv8hLrrAlDvIgThCpuyVb9aVAnnPGzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：SQL Server ReportViewer
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

SQL Server ReportViewer page exposed.

## PoC

```yaml
id: sql-server-reportviewer

info:
  name: SQL Server ReportViewer - Exposure
  author: kazet
  severity: high
  description: SQL Server ReportViewer page exposed.
  reference:
    - https://learn.microsoft.com/en-us/sql/reporting-services/create-deploy-and-manage-mobile-and-paginated-reports?view=sql-server-ver16
  classification:
    cpe: cpe:2.3:a:microsoft:sql_server:*:*:*:*:*:*:*:*
  metadata:
    verified: true
    max-request: 2
    vendor: microsoft
    product: sql_server
    google-query: inurl:"/Reports/Pages/Folder.aspx"
  tags: misconfig,sql,report,exposure,vuln

http:
  - raw:
      - |
        GET /Reports/Pages/Folder.aspx HTTP/1.1
        Host: {{Hostname}}
      - |
        GET /ReportServer/Pages/Folder.aspx HTTP/1.1
        Host: {{Hostname}}

    matchers:
      - type: dsl
        dsl:
          - "status_code_1 == 200 && status_code_2 != 401"
          - "contains(body, 'Data Source') && contains(body, 'SQL Server Reporting Services')"
        condition: and
# digest: 4a0a00473045022068fbab3c4015eb549ff93a495a2dd475f2687b4298e6a32c04e7b4f595cd02a60221008f867764f22a3b45ebbe1f08b19e87d9153750f09aa12becd93086298c55187d:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_sql-server-reportviewer-sql-server-reportviewer-exposure.yaml`](../../pocs/2025/2025_sql-server-reportviewer-sql-server-reportviewer-exposure.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/sql-server-report-viewer.yaml
- https://www.scribd.com/document/750003702/nykaa
- https://www.mdsec.co.uk/2020/02/cve-2020-0618-rce-in-sql-server-reporting-services-ssrs/
- https://learn.microsoft.com/en-us/sql/reporting-services/application-integration/integrating-reporting-services-using-reportviewer-controls-get-started?view=sql-server-ver17
- https://learn.microsoft.com/en-us/sql/reporting-services/application-integration/integrating-reporting-services-using-reportviewer-controls?view=sql-server-ver17
- https://odetocode.com/articles/128.aspx
- https://www.mssqltips.com/sqlservertip/3360/sql-server-reporting-services-reportviewer-control-for-windows-applications/

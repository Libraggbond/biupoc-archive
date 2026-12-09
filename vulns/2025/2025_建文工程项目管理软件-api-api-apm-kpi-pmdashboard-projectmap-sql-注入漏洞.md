---
title: 建文工程项目管理软件 /api/api/APM/KPI/PMDashBoard/ProjectMap SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 建文工程项目管理软件
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6UGk4VX7jpxcrxyq0BCJg1RVYBmIItyVAwGx9Nd8uhHV_mNP1ZS-FsN9CdXV2rmcuVp-X2rh4rY0EUgaSMMqZgWwWAffIR4uCxx5k1aW9fCRLyCTrrP-0k05ctqL-Z2TbBu9MZbFzrmQSGC8lBHBJQ
references:
- https://github.com/adminlove520/vulnerability/blob/main/J18-2%E5%BB%BA%E6%96%87-%E5%B7%A5%E7%A8%8B%E9%A1%B9%E7%9B%AE%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-SQL.pdf
- https://github.com/adysec/POC/blob/main/wpoc/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FBusinessManger.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028786.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdesktop.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028817.html
- https://www.ddpoc.com/DVB-2025-10373.html
- https://cn-sec.com/archives/4806573.html
- https://ddpoc.com/DVB-2023-5626.html
- https://www.ddpoc.com/DVB-2021-2692.html
- https://www.ddpoc.com/DVB-2021-2693.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41232
---

# 建文工程项目管理软件 /api/api/APM/KPI/PMDashBoard/ProjectMap SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6UGk4VX7jpxcrxyq0BCJg1RVYBmIItyVAwGx9Nd8uhHV_mNP1ZS-FsN9CdXV2rmcuVp-X2rh4rY0EUgaSMMqZgWwWAffIR4uCxx5k1aW9fCRLyCTrrP-0k05ctqL-Z2TbBu9MZbFzrmQSGC8lBHBJQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：建文工程项目管理软件
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

建文工程项目管理软件的 /api/api/APM/KPI/PMDashBoard/ProjectMap 接口存在 SQL 注入漏洞，攻击者可通过构造恶意请求注入 SQL Server 语句，利用 UNION ALL SELECT 拼接查询获取数据库敏感信息（如库名、版本、系统用户等），进一步可能导致业务数据泄露或服务器控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adminlove520/vulnerability/blob/main/J18-2%E5%BB%BA%E6%96%87-%E5%B7%A5%E7%A8%8B%E9%A1%B9%E7%9B%AE%E7%AE%A1%E7%90%86%E8%BD%AF%E4%BB%B6-SQL.pdf
- https://github.com/adysec/POC/blob/main/wpoc/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FBusinessManger.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028786.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E5%BB%BA%E6%96%87%E5%B7%A5%E7%A8%8B%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fdesktop.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3028817.html
- https://www.ddpoc.com/DVB-2025-10373.html
- https://cn-sec.com/archives/4806573.html
- https://ddpoc.com/DVB-2023-5626.html
- https://www.ddpoc.com/DVB-2021-2692.html
- https://www.ddpoc.com/DVB-2021-2693.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-41232

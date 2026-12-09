---
title: 万户ezOFFICE协同平台 /defaultroot/iWebOfficeSign/OfficeServer.jsp/../../modules/hrm/report/customize/checkSQL_httprequest.jsp SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 万户
product: 万户ezOFFICE
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HfxSeU2ZXse_WGrUyMDkgorVnfYqBWSBkPgYpeEDsjh5ORl_K3r2oPi8KQWm-p4RRVGcDS0Wbi_bWmNf0EzmHhBDlE3gibXYa9gAODRVnSwVjWdbLQRh_E9zPO0vixcy8A9EOPVd_e71RjScwicuf0yJ1lMNhGh-DlPhGnJtHtv9pu8BpUy-iMUrTlOqHs-Vx0VzQw7f-aZ654wmEIXOYFpZbEY
references:
- https://www.ddpoc.com/DVB-2023-5332.html
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/53794
- https://www.ddpoc.com/DVB-2025-9980.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html
---

# 万户ezOFFICE协同平台 /defaultroot/iWebOfficeSign/OfficeServer.jsp/../../modules/hrm/report/customize/checkSQL_httprequest.jsp SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HfxSeU2ZXse_WGrUyMDkgorVnfYqBWSBkPgYpeEDsjh5ORl_K3r2oPi8KQWm-p4RRVGcDS0Wbi_bWmNf0EzmHhBDlE3gibXYa9gAODRVnSwVjWdbLQRh_E9zPO0vixcy8A9EOPVd_e71RjScwicuf0yJ1lMNhGh-DlPhGnJtHtv9pu8BpUy-iMUrTlOqHs-Vx0VzQw7f-aZ654wmEIXOYFpZbEY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万户ezOFFICE
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

万户ezOFFICE协同平台是一款企业协同办公平台，提供文档管理、流程审批等功能。该漏洞存在于/defaultroot/iWebOfficeSign/OfficeServer.jsp/../../modules/hrm/report/customize/checkSQL_httprequest.jsp路径中，攻击者可以通过构造恶意的SQL语句，利用SQL注入漏洞获取数据库中的敏感信息，甚至可能导致数据库被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5332.html
- https://www.gm7.org/archives/32778
- https://www.gm7.org/archives/53794
- https://www.ddpoc.com/DVB-2025-9980.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7ezoffice%E5%8D%8F%E5%90%8C%E5%8A%9E%E5%85%AC%E5%B9%B3%E5%8F%B0SignatureEditFrm%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2480075.html
- https://mrxn.net/jswz/defaultroot-ezOFFICE-DocumentHistory-sqli.html

---
title: 昂捷 ERP /EnjoyRMIS_WS/WS/OA/CWSOffice.asmx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 昂捷ERP
published: '2025-08-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IUW8d6CnIAICQHaLwVEHaP-t0uwz1lBYSpiYrMBnXszXLLqRtF9VQct1oElwIc5Tpj72wSRhSx3Y9L6ScDxM61YtofBmCrYlqQXjn5jMAtcbVsKRO2w
references:
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EnjoyRMIS/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://www.ddpoc.com/DVB-2025-10024.html
- https://zone.ci/secarticles/wx/488742.html
---

# 昂捷 ERP /EnjoyRMIS_WS/WS/OA/CWSOffice.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IUW8d6CnIAICQHaLwVEHaP-t0uwz1lBYSpiYrMBnXszXLLqRtF9VQct1oElwIc5Tpj72wSRhSx3Y9L6ScDxM61YtofBmCrYlqQXjn5jMAtcbVsKRO2w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：昂捷ERP
- **收录日期**：2025-08-29
- **PoC 状态**：Not yet public

## 描述

深圳市昂捷信息技术股份有限公司昂捷-ERP EnjoyRMIS_WS信息泄露，攻击者可通过此漏洞获取敏感信息。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E6%98%82%E6%8D%B7ERP/%E6%98%82%E6%8D%B7ERP%20WebService%E6%8E%A5%E5%8F%A3%20SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(QVD-2023-45071).md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EnjoyRMIS/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/enjoyrmis-ws-approve-cwsapprove-sqli.html
- https://mrxn.net/jswz/enjoyrmis-ws-reporttool-cwsqry-stablename-sqli.html
- https://www.ddpoc.com/DVB-2025-10024.html
- https://zone.ci/secarticles/wx/488742.html
